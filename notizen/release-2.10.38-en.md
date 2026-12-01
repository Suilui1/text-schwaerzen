# Text schwärzen Plus 2.10.38

## Fixed: author and licence were nowhere

Julius sent the Ubuntu install dialog for the Debian package:

```
Unknown author          Licence: Unknown
```

Two gaps, both closed:

- **There was no LICENSE file.** The MIT licence now sits in the repository and travels
  inside the package. The build had been skipping it silently with `|| true` — that is
  removed; a missing LICENSE now stops the build.
- **There were no AppStream details.** Ubuntu reads name, summary, developer and licence
  not from the `.deb` but from `de.juliusk.textschwaerzen.metainfo.xml`. The file lives in
  `tools/appstream/` and is packed into `/usr/share/metainfo/`; the build validates it with
  `appstreamcli validate`.

The line "Full access" stays: a `.deb` installs into `/usr`, which is system-wide. A build
without that permission would be a Flatpak — a separate step, not a fault.
