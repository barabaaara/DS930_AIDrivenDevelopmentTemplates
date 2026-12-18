# 原典参照・対応表

原典：デジタル庁「AI駆動開発実践ガイドブック（DS-930）」1.0、2026-12-17。参考（Informative）文書。政府専用の上位規範、調達・情報分類・組織承認・報告義務は各環境で別途確認。以下は主な対応の整理であり、逐条適合の証明ではない。

- [発表ページ](https://www.digital.go.jp/press/f6c7d91a-85ac-48ce-b5d8-c6dbb2495c79)
- [原典PDF](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf)
- [Codexの指示ファイル](https://developers.openai.com/codex/guides/agents-md)
- [Claude Code公式ドキュメント](https://code.claude.com/docs/en/overview)
- [GitHubの保護ブランチ](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches)

| DS-930節（本文ページ） | 反映先 | 取扱い |
|---|---|---|
| 1.1〜1.2（1〜10） | README、標準、AGENTS | 基本方針を採用 |
| 1.3（11〜15） | security-and-ai-use、AI利用計画 | 民間向け分類に読み替え。組織規程優先 |
| 1.4（16〜25） | 役割、AI利用計画/ログ、事故対応 | 責任分界、契約、ログ。正式組織承認省略不可（政府案件） |
| 1.5（26〜28） | 標準、GitHub設定、PR | 版、承認、正本、差分管理 |
| 1.6.1〜1.6.6（29〜34） | 品質・セキュリティ基準、テスト、ゲート、CI | 人間承認、独立検証、機械チェック、脆弱性評価 |
| 1.6.7〜1.6.8（35〜39） | 要件、設計、品質、公開チェック | 利用者中心、倫理、ライセンス |
| 1.7.1〜1.7.3（40〜42） | 7工程成果物、トレース表 | 工程維持、AI可読 |
| 1.7.4〜1.7.6（42〜45） | AI利用計画、標準、タスク指示 | 費用、調査/方針/実装/検証、停止ルール |
| 1.8（46〜47） | AI利用計画、ツール承認票 | ツール選定。政府調達は別途 |
| 2.1（48〜51） | AGENTS、ツール別入口、Skills | 共通正本、短い入口、詳細を分離 |
| 2.2（52〜61） | 02_AI指示プロンプト、設計/テスト/保守テンプレート | 独自の指示例。原文プロンプトの転載ではない |
| 2.3.1〜2.3.5（62〜70） | 権限制御、外部連携、RAG | 実設定は環境・版に合わせて確認 |
| 2.3.6〜2.3.7（70〜73） | CI、PR、品質計画、レビュー | 汎用CI起動枠と導入手順。スタック別実スキャナーは別途 |
| 2.4 A〜E（74〜80） | 03_チェックリスト 01/03/04/05/06 | 原典5種を民間用に再構成。品質確認票を追加 |

独自追加：G0〜G7の番号、ID規約、プロファイル、CI用JSON/スクリプト、実装・検証ロール、GitHub Issue/PR、成果物配置、変更承認台帳。数値の例は初期提案で、プロジェクトごとに人間が承認する。
