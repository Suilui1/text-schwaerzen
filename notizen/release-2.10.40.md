# Text schwärzen Plus 2.10.40

## Linux aktualisiert sich mit apt

Julius: **„ich habe probleme mit der linux installation vor allem dem updaten"**. Jetzt gibt
es eine Paketquelle — einrichten, dann genügt `sudo apt update && sudo apt upgrade`:

```
echo "deb [trusted=yes] https://suilui1.github.io/text-schwaerzen-plus/ ./" \
  | sudo tee /etc/apt/sources.list.d/text-schwaerzen-plus.list
sudo apt update && sudo apt install text-schwaerzen-plus
```

Die Quelle wird bei jedem Kennzeichen neu gebaut (`tools/baue_apt_quelle.py`), mit
Prüfsummen; geprüft wie apt prüft: Prüfsummen in `Release` stimmen, `.deb` in `Packages`
stimmt in Größe und SHA256. Das `.deb` wird jetzt mit gzip gepackt.
