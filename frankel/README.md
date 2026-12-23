# フランケル LP

## デザイナーの方へ（ここから始めてください）

**作業するのは、このリポジトリの `frankel/` フォルダの中だけです。** 以下のパスは、すべて `frankel/` から見た場所です。ほかのフォルダ（川崎タカシのサイト）は変更しないでください。

`docs/design-prompt.md` の依頼文のとおりに、フランケル『炎の年末独占プラン』のLP（縦スワイプ）を作ってください。

- 原稿の全文は `docs/manuscript.md`。言い回しは変えない
- 絵は `assets/character` と `assets/scene`。これを主役にして、場面ごとに使う
- いちばん大事なのは上品さ。川崎タカシのLPとは全く別物にする
- 公開するファイルは `nenmatsu/` フォルダに入れる
- できたら `main` にコミットしてプッシュする

## このリポジトリについて

競馬予想家・フランケル（X：@08Frankel）のLP。ドメインは `clubfrankel.com`（Cloudflare）。LPはサブドメインに置く（『炎の年末独占プラン』は `nenmatsu.clubfrankel.com` の予定）。

- 依頼文：`docs/design-prompt.md`
- 原稿の全文：`docs/manuscript.md`
- 猫のキャラクター（文字なし・背景透明）：`assets/character/`
- 告知画像（世界観の参考）：`assets/reference/`
- 公開するもの：`nenmatsu/` だけ（Vercelプロジェクト `frankel-nenmatsu`、Root Directory は `frankel/nenmatsu`。DNSはCloudflareに CNAME `nenmatsu` → `2a159349fa1df166.vercel-dns-016.com`（DNS only））
