# auto_rx + correção APRS (build automatizado)

Esta branch (`ci`) não contém código do auto_rx. Ela guarda só:

- `.github/workflows/build-aprs.yml`: verifica a cada 6 h se saiu release nova do
  [projecthorus/radiosonde_auto_rx](https://github.com/projecthorus/radiosonde_auto_rx),
  aplica a correção APRS e publica a imagem multi-arch no Docker Hub
- `patches/apply_aprs_patch.py`: a correção (inclui a versão do auto_rx no logon APRS-IS)
- `.last-built`: última tag publicada (gravada automaticamente)

## Tags da imagem

| Tag | Conteúdo |
|---|---|
| `jjamancio/auto_rx_multiarch:latest` | última release do upstream + correção APRS |
| `jjamancio/auto_rx_multiarch:v1.9.0-aprs` | versão fixa, para quem quer controlar quando atualizar |

Plataformas: `linux/amd64`, `linux/arm64`, `linux/arm/v7`.

## Atualizar

```bash
docker pull jjamancio/auto_rx_multiarch:latest
docker compose up -d   # ou recrie o container como preferir
```

Se o upstream mudar o código e a correção não puder ser aplicada, o build falha,
uma issue é aberta neste repositório e a tag `:latest` continua na versão anterior.
