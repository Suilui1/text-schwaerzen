# Text schwärzen Plus 2.10.40

## Linux now updates with apt

Julius: **"I have problems with the Linux installation, especially updating"**. Until now
every release had to be downloaded by hand and installed with `sudo dpkg -i`. There is now a
**package source**:

```
echo "deb [trusted=yes] https://suilui1.github.io/text-schwaerzen-plus/ ./" \
  | sudo tee /etc/apt/sources.list.d/text-schwaerzen-plus.list
sudo apt update
sudo apt install text-schwaerzen-plus
```

From then on, every new release is one command:

```
sudo apt update && sudo apt upgrade
```

The source is rebuilt on every tag: `tools/baue_apt_quelle.py` reads the control fields
straight out of the `.deb` (no dpkg-dev needed) and writes `Packages`, `Packages.gz` and
`Release` with sizes and checksums; the build pushes them to the `apt` branch served by
GitHub Pages.

**Verified the way apt verifies:** the checksums in `Release` match the lists, and the
served `.deb` has exactly the size and SHA256 that `Packages` declares.

Also: the `.deb` is now packed with **gzip** (`dpkg-deb -Zgzip`) — without that, dpkg-deb
since Ubuntu 22.04 uses zstd, which older tools cannot read.
