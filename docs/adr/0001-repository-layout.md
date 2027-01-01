# ADR 0001：Monorepo 結構與依賴規則

狀態：已採用

## 決定

頂層按角色與所有權分，不按語言分。語言只是服務的實作細節。

## 依賴規則（`tools/check_boundaries.py` 強制）

| 從 | 可以依賴 |
|---|---|
| 服務、app | 自己、同領域 libs、`libs/`、`contracts/` |
| 領域 libs | 自己、同領域其他 libs、`libs/`、`contracts/` |
| `libs/` | `libs/` |
| `contracts/` | `contracts/` |

服務之間只透過 API 或事件溝通，各自擁有自己的資料。

檢查範圍是 `service.toml` 的 `depends_on` 與 Go / Python / TS 的 import。
它看不到執行期用字串組出的路徑或 Dockerfile 的 `COPY`，這些靠 code review。

## 建置工具

先用各語言原生工具加 `make`，CI 依 `depends_on` 只建受影響的服務。
服務數量或建置時間大到撐不住時，再評估 Nx 或 Bazel。

## 共用程式庫

至少兩個使用者才放進 `libs/`。例外：`libs/go/observability` 是骨架的示範。
