# quoc-studio

[English](README.md) | **Tiếng Việt**

**Bộ skill bắt AI test và review code bằng agent riêng trước khi merge.** Dùng với Claude Code, Codex, OpenCode.

![3 bước dùng quoc-studio](docs/quoc-studio-quick.vi.png)

## Vì sao cần

AI báo “xong” nhưng chưa ai kiểm tra. Ở đây một agent khác chạy thử, một agent khác nữa review.

## Cần gì, gõ nấy

| Bạn cần | Gõ |
|---|---|
| Sửa lỗi, thêm tính năng | `/quoc-studio` + việc cần làm |
| Lên kế hoạch trước khi code | `/quoc-studio Lên kế hoạch cho <tính năng>, chưa code` |
| Review branch hoặc PR | `/quoc-studio Review branch <tên>` |
| Hiểu code chạy thế nào | `/how` |
| Biết vì sao làm vậy | `/why` |
| Truy lỗi khó | `/diagnosing-bugs` |
| Chứng minh chạy được thật | `/real-test` |
| Xem còn sót gì | `/foresee` |
| Xem sửa vậy có vỡ gì không | `/blast-radius` |
| Kiểm tra bảo mật | `/security-check` |
| Làm cho nhanh hơn | `/optimize-performance` |
| Làm hoặc soát giao diện | `/ui` |
| Xét số đo trông lạ | `/sense-check` |
| Chọn giữa nhiều cách | `/deep-question` |
| Viết docs, mô tả PR | `/write-for-human` |
| Nhớ lại đang làm dở gì | `/recall` |

Tổng cộng 48 skill, mỗi thư mục một skill. Trong Codex, gõ `$` thay cho `/`. Sửa code sẽ có tester, grader và reviewer nên mất vài phút.

## Cài đặt

Chọn một cách. Cài hai cách thì mỗi skill hiện hai lần.

Claude Code:

```sh
claude plugin marketplace add ducquocai/quoc-studio && claude plugin install quoc-studio@quoc-studio
```

Codex và agent khác:

```sh
npx skills@latest add ducquocai/quoc-studio
```

App Claude: **Customize > Plugins > Add > Add marketplace**, nhập `ducquocai/quoc-studio`, rồi thêm plugin `quoc-studio`.

Claude Code đọc `.claude/skills`, không đọc `.agents/skills`. Nếu dự án để skill ở `.agents/skills` và chưa có `.claude/skills` (macOS, Linux, WSL): `mkdir -p .claude && ln -s ../.agents/skills .claude/skills`.

Xong thì mở phiên mới.

## Model

Mỗi ô là **làm · review · chấm**, kèm reasoning effort.

| Chế độ | Anthropic | OpenAI | Google |
|---|---|---|---|
| `budget` (mặc định) | Sonnet medium · Opus medium · Sonnet high | Terra medium · Sol medium · Terra high | Gemini 4 Hydrogen medium · Neon medium · Hydrogen high |
| `cheap` | Haiku xhigh · Opus medium · Sonnet high | Luna xhigh · Sol medium · Sol high | Gemini 4 Hydrogen medium · Neon medium · Hydrogen high |
| `heavy` | Opus medium · Fable xhigh · Sonnet high | Sol medium · Astra xhigh · Terra high | Gemini 4 Neon medium · Carbon high · Hydrogen high |

Model review trong bảng chỉ dùng cho thay đổi rủi ro, chọn thiết kế, và lỗi còn lại sau một lần sửa hỏng. Ở `budget` và `cheap`, các review khác dùng model chấm điểm.

Đổi bằng `/setup-quoc-studio cheap` hoặc `heavy`. Google chưa chạy được, tạm bỏ qua. Hãng khác và `custom`: [models.md](quoc-studio/models.md).

## Chạy thật

| Việc | Thời gian | Chi phí | Kết quả |
|---|---|---|---|
| Sửa lỗi 100 chia 3 chỉ thu được 99,99 | 7 phút | $0,79 | 1.400 ca test: bản cũ sai 1.105, bản mới sai 0 |
| Lên kế hoạch thêm tiền tip | dưới 1 phút | $0,10 | Kế hoạch và 3 câu hỏi |
| Review branch mới | dưới 1 phút | $0,14 | 3 lỗi phải sửa trước khi merge |

App demo nhỏ, Sonnet 5.5, giá niêm yết, mỗi việc chạy một lần. [Câu lệnh và kết quả](docs/demo.md) (tiếng Anh).

## Thêm

| Muốn | Làm |
|---|---|
| Nhắc agent dùng khi làm việc với code | `hooks/install.sh` từ bản clone, gỡ bằng `--remove` (không áp dụng cho bản plugin) |
| Chặn lỗi tốn tiền trong Claude Code (gọi tiếp agent quá muộn, dùng Opus không nêu lý do, `main` chưa pull sau khi merge) | Thêm `python3 <clone>/hooks/guard.py` làm hook `PreToolUse` (matcher `Agent\|SendMessage`) và hook `Stop` |
| Giữ cache subagent lâu hơn trong Claude Code | Trả lời có khi quoc-studio hỏi, hoặc chạy `/setup-quoc-studio`: cache subagent giữ 1 giờ và chạy tối đa 4 subagent cùng lúc. Ghi cache 1 giờ đắt hơn, nên chỉ lợi khi agent nghỉ quá 5 phút (chưa đo). Muốn bỏ thì xóa `subagentPromptCacheTtl` và `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` trong `settings.json` |
| Cập nhật | `claude plugin marketplace update quoc-studio && claude plugin update quoc-studio@quoc-studio` hoặc `npx skills@latest update`. App: **Check for updates** |

Dựa trên [pstack](https://github.com/backnotprop/pstack) (Lauren Tan), [mattpocock/skills](https://github.com/mattpocock/skills) (Matt Pocock), [pi-autoresearch](https://github.com/davebcn87/pi-autoresearch) (Tobi Lutke, David Cortés; ý tưởng từ [karpathy/autoresearch](https://github.com/karpathy/autoresearch)), [show-me](https://github.com/humanlayer/skills) (Dex Horthy). MIT. [Giấy phép](THIRD-PARTY-NOTICES.md).
