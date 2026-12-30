import i18n from '.'
import type { Word } from '@/typings'

export const isVietnamese = () => i18n.language === 'vi'

/** The parts of speech of a word with their meanings, as "n:...|v:...". See scripts/vi/README.md. */
type Meanings = Record<string, string | undefined>
let meanings: Promise<Meanings> | undefined
let sentences: Promise<Meanings> | undefined
let articles: Promise<Record<string, string[] | undefined>> | undefined

async function download<T>(file: string): Promise<T> {
  const prefix = REACT_APP_DEPLOY_ENV === 'pages' ? '/qwerty-learner' : ''
  const response = await fetch(`${prefix}/vi/${file}.json`)
  if (!response.ok) throw new Error(`Failed to load the Vietnamese ${file}: ${response.status}`)
  return response.json()
}

/** All dictionaries share one file, so it is loaded once. */
export function loadMeanings(): Promise<Meanings> {
  meanings ??= download<Meanings>('dict').catch((error) => {
    meanings = undefined
    throw error
  })
  return meanings
}

/** The translations of example sentences by their English. Without a connection, the English stands alone. */
export function loadSentenceTranslations(): Promise<Meanings> {
  sentences ??= download<Meanings>('examples').catch(() => {
    sentences = undefined
    return {}
  })
  return sentences
}

/** The translations of the sentences of an article, in their order. Most articles have none yet. */
export async function loadArticleTranslation(id: string): Promise<string[] | undefined> {
  articles ??= download<Record<string, string[] | undefined>>('articles').catch(() => {
    articles = undefined
    return {}
  })
  return (await articles)[id]
}

const toKind = (pos: string) =>
  /^v[it]?$|^aux$|^modal$/.test(pos) ? 'v' : pos === 'a' ? 'adj' : pos === 'ad' ? 'adv' : pos === 'interj' ? 'int' : pos

/** The parts of speech that the dictionary explains, in its order. */
function readKinds(trans: string[]): string[] {
  const found = trans.join(' ').match(/\b(?:n|vt|vi|v|aux|modal|adj|adv|ad|a|prep|conj|pron|interj|int|num|art)(?=\s*(?:\.|&|\/))/g) ?? []
  return Array.from(new Set(found.map(toKind)))
}

const MAX_LINES = 3
const HAN = /[\u3400-\u9fff]/

export function toVietnamese(name: string, trans: string[], words: Meanings): string[] {
  // A dictionary that explains its words in English stays as it is.
  if (trans.join('').trim() !== '' && !HAN.test(trans.join(''))) return trans
  const own = (key: string) => (Object.prototype.hasOwnProperty.call(words, key) ? words[key] : undefined)
  const text = own(`^${name.trim()}`) ?? own(name.trim().toLowerCase())
  if (!text) return trans.length > 0 ? [`(chưa có nghĩa tiếng Việt) ${trans.join('; ')}`] : trans

  const isEnglish = text.startsWith('*')
  const parts = text.replace(/^\*/, '').split('|')
  const base = parts[0].startsWith('~') ? parts.shift()?.slice(1) : undefined
  const rows = parts.map((part) => {
    const index = part.indexOf(':')
    return { pos: part.slice(0, index), meaning: part.slice(index + 1) }
  })
  const kinds = readKinds(trans)
  const rank = (pos: string) => kinds.indexOf(toKind(pos))
  const known = rows.filter(({ pos }) => rank(pos) >= 0).sort((a, b) => rank(a.pos) - rank(b.pos))
  const shown = (known.length > 0 ? known : rows).slice(0, MAX_LINES)
  const lines = shown.map(({ pos, meaning }) => (pos ? `${pos}. ${meaning}` : meaning))
  if (isEnglish) lines[0] = `(tiếng Anh) ${lines[0]}`
  if (base) lines[0] = `(từ gốc: ${base}) ${lines[0]}`
  return lines
}

export async function translateWords(words: Word[]): Promise<Word[]> {
  const loaded = await loadMeanings()
  return words.map((word) => ({ ...word, trans: toVietnamese(word.name, word.trans, loaded) }))
}
