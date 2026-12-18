# 原典参照・対応表

原典：デジタル庁「AI駆動開発実践ガイドブック（DS-930）」1.0、2026-12-17。参考（Informative）文書。政府専用の上位規範、調達・情報分類・組織承認・報告義務は各環境で別途確認。以下は主な対応の整理であり、逐条適合の証明ではない。

- [発表ページ](https://www.digital.go.jp/press/f6c7d91a-85ac-48ce-b5d8-c6dbb2495c79)
- [原典PDF](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf)
- [Codexの指示ファイル](https://developers.openai.com/codex/guides/agents-md)
- [Claude Code公式ドキュメント](https://code.claude.com/docs/en/overview)
- [GitHubの保護ブランチ](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches)

| DS-930節（本文頁） | 扱い | 反映先と案件ごとの判断 |
|---|---|---|
| 1.1～1.2（1～10） | 採用 | [基本方針](development-standard.md)・[共通指示](../../AGENTS.md) |
| 1.3（11～15） | 簡略化 | [情報管理](security-and-ai-use.md)で民間向け区分を使用。利用条件は[環境承認](../01_企画/ai-use-plan.md)で確定 |
| 1.4（16～25） | 案件で設定 | [役割](agent-roles.md)・[操作記録](../09_プロジェクト管理/README.md)・[委託時の確認](../../03_チェックリスト/01-start.md)・[事故記録](../08_運用・保守/incident-template.md) |
| 1.5（26～28） | 採用 | [版・承認](../09_プロジェクト管理/gates.md)・[GitHub設定](github-setup.md)・[PR](../../.github/pull_request_template.md) |
| 1.6.1～5（29～34） | 採用 | [品質基準](quality-policy.md)・[品質評価](../06_品質確認/quality-report.md)・[継続計測](../09_プロジェクト管理/metrics.csv) |
| 1.6.6（34～35） | 案件で設定 | [診断計画](../03_設計/threat-model.md)と[継続照合](../08_運用・保守/runbook.md)・[対応期限](../09_プロジェクト管理/risks.md) |
| 1.6.7～8（35～39） | 採用 | [利用者への影響](../02_要件定義/requirements.md)・[権利確認](security-and-ai-use.md)・[採用判断](../04_実装/task-plan-template.md) |
| 1.7.1～3（40～42） | 採用 | [7活動と承認順序](development-standard.md)・[対応表](../09_プロジェクト管理/traceability.csv) |
| 1.7.4～6（42～45） | 採用 | [費用・作業範囲](../01_企画/ai-use-plan.md)・[着手と停止](../../02_AI指示プロンプト/04-task-investigation.md) |
| 1.8（46～47） | 案件で設定 | [選定・移行・ローカルモデルの確認](security-and-ai-use.md)。政府固有の調達手続は民間用途では適用外 |
| 2.1（48～51） | 採用 | [共通正本](../../AGENTS.md)・[ツール別入口](../../CLAUDE.md)・[手順](../../.agents/skills/ds930-development/SKILL.md) |
| 2.2（52～61） | 簡略化 | [工程別指示](../../02_AI指示プロンプト/README.md)を再構成。[実装](../../02_AI指示プロンプト/05-tdd.md)・[検証](../../02_AI指示プロンプト/06-test.md)・[公開](../../02_AI指示プロンプト/09-release.md) |
| 2.3.1～5（62～70） | 案件で設定 | [権限制御・MCP・API・RAG](security-and-ai-use.md)・[拒否試験](../01_企画/ai-use-plan.md) |
| 2.3.6～7（70～73） | 案件で設定 | [CI](../../.github/workflows/quality.yml)・[実検査設定](../../04_設定/quality.json)・[製品内LLMとレビュー](../06_品質確認/review-report.md) |
| 2.4 A・B（74～77） | 採用 | [開始](../../03_チェックリスト/01-start.md)・[品質](../../03_チェックリスト/02-quality.md)・[公開](../../03_チェックリスト/03-release.md) |
| 2.4 C・D（78～80） | 簡略化 | [事故対応](../../03_チェックリスト/04-incident.md)と[AI可読性](../../03_チェックリスト/05-ai-ready.md)を民間用に再構成 |
| 2.4 E（80） | 案件で設定 | [期限付き試行の簡易承認](../../03_チェックリスト/06-tool-approval.md)。組織が認めた場合に限定 |

独自追加：G0〜G7の番号、ID規約、プロファイル、CI用JSON/スクリプト、実装・検証ロール、GitHub Issue/PR、成果物配置、変更承認台帳。数値の例は初期提案で、プロジェクトごとに人間が承認する。
