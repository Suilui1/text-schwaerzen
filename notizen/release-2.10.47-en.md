# Text schwärzen Plus 2.10.47

## The Android name, and two sentences about installing

**1. The name was still the old one on Android.** Julius (App info): **"Text schwärzen"**.
The string in `strings.xml` had long been "Text schwärzen Plus", but the **manifest**
carried the name literally: `android:label="Text schwärzen"`. It now points to
`@string/app_name` — verified on the built APK: `application-label:'Text schwärzen Plus'`.

**2. The installation note was too strict.** Julius: **"that only applies to a first
install; as an update over an existing installation the password is enough"**. Correct — the
approval (System Settings → "Open Anyway") is only needed **the first time**. The DMG now
says so in its own paragraph.

"""
t = None
