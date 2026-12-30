import en from '@/locales/en/translation.json'
import vi from '@/locales/vi/translation.json'
import zh from '@/locales/zh/translation.json'
import { safeStorage } from '@/utils/safeStorage'
import i18n from 'i18next'
import { initReactI18next } from 'react-i18next'

export type InterfaceLanguage = 'vi' | 'zh' | 'en'

const STORAGE_KEY = 'interfaceLanguage'

// Both files must have the same keys, so a missing translation fails the type check.
const translations: Record<InterfaceLanguage, typeof zh & typeof en> = { vi, zh, en }

const LANGUAGES: readonly unknown[] = ['vi', 'zh', 'en'] satisfies InterfaceLanguage[]
const isLanguage = (value: unknown): value is InterfaceLanguage => LANGUAGES.includes(value)

/** This version is for people who speak Vietnamese, so it starts in Vietnamese. Only a choice is saved. */
const getInitialLanguage = (): InterfaceLanguage => {
  const saved = safeStorage.getItem(STORAGE_KEY)
  return isLanguage(saved) ? saved : 'vi'
}

function updateDocument(language: string) {
  document.documentElement.lang = language === 'zh' ? 'zh-Hans' : language
  document.title = i18n.t('app.pageTitle')
}

i18n.on('languageChanged', updateDocument)

i18n.use(initReactI18next).init({
  resources: {
    vi: { translation: translations.vi },
    zh: { translation: translations.zh },
    en: { translation: translations.en },
  },
  lng: getInitialLanguage(),
  fallbackLng: 'en',
  // The resources are bundled, so there is nothing to wait for.
  initImmediate: false,
  interpolation: { escapeValue: false },
})

/** The meanings of the words are loaded in the language of the interface, so to or from Vietnamese the page starts anew. */
function switchTo(language: InterfaceLanguage) {
  if ((language === 'vi') !== (i18n.language === 'vi')) window.location.reload()
  else i18n.changeLanguage(language)
}

// The introduction can change the language, in another tab or while this page waits behind it in the history.
function followLanguage() {
  const saved = safeStorage.getItem(STORAGE_KEY)
  if (isLanguage(saved) && saved !== i18n.language) switchTo(saved)
}
window.addEventListener('storage', ({ key }) => key === STORAGE_KEY && followLanguage())
window.addEventListener('pageshow', ({ persisted }) => persisted && followLanguage())

export function changeInterfaceLanguage(language: InterfaceLanguage) {
  safeStorage.setItem(STORAGE_KEY, language)
  switchTo(language)
}

export default i18n
