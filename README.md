# Playground

多語言（Go / Python / TypeScript）微服務 Monorepo 骨架。

## 結構

| 目錄 | 內容 |
|---|---|
| `contracts/` | 跨服務契約（OpenAPI、事件 JSON Schema） |
| `domains/<領域>/services/` | 各業務領域的服務 |
| `domains/<領域>/libs/` | 領域內共用程式庫（需要時才建立） |
| `apps/` | 使用者端與 BFF |
| `libs/<語言>/` | 跨領域共用程式庫 |
| `platform/` | 基礎設施（Terraform、K8s） |
| `tools/` | 依賴邊界檢查、受影響範圍計算 |
| `docs/` | ADR、runbook |

## 使用

需要 Go、Node、Python（版本見 `mise.toml`）與 `make`。

```bash
make setup   # 安裝相依套件
make check   # 邊界檢查 + 全部 lint / test / build
make demo    # 下一張訂單，事件經 pipe 交給通知 worker
```

單一服務：`make -C domains/ordering/services/order-api test`

## 新增服務

1. 建在 `domains/<領域>/services/<名稱>/`（BFF、前端放 `apps/`）。
2. 加上 `service.toml`，宣告 `name`、`owner`、`tier`、`depends_on`。
3. 加上 `Makefile`，提供 `build`、`test`、`lint`、`run`。

CI 會依 `service.toml` 自動找到服務，不必改 pipeline。依賴規則見
[ADR 0001](docs/adr/0001-repository-layout.md)。

## 尚未包含

訊息佇列、資料庫（因此沒有 `migrations/`）、實際部署設定、Protobuf/gRPC、
跨服務 e2e 測試。訂單只記在日誌與事件裡，事件以 stdout 代替 broker。
