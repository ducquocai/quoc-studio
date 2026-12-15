# quoc-studio

[English](README.md) | **Tiếng Việt**

![3 bước dùng quoc-studio](docs/quoc-studio-quick.png)

Bộ skill giúp AI sửa code, tự kiểm tra rồi mới merge. Dùng được với Claude Code, Codex, OpenCode.

## Cài

Claude Code:

```sh
claude plugin marketplace add ducquocai/quoc-studio && claude plugin install quoc-studio@quoc-studio
```

Codex và agent khác:

```sh
npx skills@latest add ducquocai/quoc-studio
```

App Claude: **Customize > Plugins > Add > Add marketplace**, nhập `ducquocai/quoc-studio`.

## Dùng

Mở phiên mới. Gõ `/quoc-studio` rồi nói việc cần làm (Codex: `$quoc-studio`).

| Muốn | Gõ |
|---|---|
| Sửa lỗi | `/quoc-studio Chạy X thì ra Y, đúng phải là Z. Sửa đi.` |
| Thêm tính năng | `/quoc-studio Thêm X. Lên kế hoạch trước, chưa code.` |
| Review branch | `/quoc-studio Review branch X so với main. Đừng sửa code.` |
| Đổi model | `/setup-quoc-studio cheap` hoặc `heavy` |

## Demo thật

App chia tiền nhỏ, mỗi việc chạy một lần.

| Việc | Thời gian | Chi phí | Kết quả |
|---|---|---|---|
| Sửa lỗi 100 chia 3 bị thiếu 1 xu | 7 phút | $0,79 | 1.400 ca test: bản cũ sai 1.105, bản mới sai 0 |
| Lên kế hoạch thêm tiền tip | dưới 1 phút | $0,10 | Kế hoạch và 3 câu hỏi |
| Review branch mới | dưới 1 phút | $0,14 | 3 lỗi phải sửa trước khi merge |

Câu lệnh đầy đủ và kết quả: [bản tiếng Anh](README.md#demo).

Chi tiết model, skill và giấy phép: [README tiếng Anh](README.md).
