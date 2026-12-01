# Text schwärzen Plus 2.10.47

## Der Name auf Android und zwei Sätze zur Installation

1. **App-Info zeigte „Text schwärzen"** — das Manifest trug den Namen fest, obwohl
   `strings.xml` längst „Text schwärzen Plus" sagte. Jetzt `@string/app_name`; an der
   gebauten APK geprüft: `application-label:'Text schwärzen Plus'`.
2. **Die Freigabe gilt nur für die Erstinstallation.** Beim Update über eine bestehende
   Installation genügt Doppelklick und Paßwort. Neuer Absatz in der DMG.
