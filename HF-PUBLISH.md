# Hugging Face 发布 / Publishing

GitHub holds source, tests, and evaluation records. HF holds only approved inference artifacts, Gold dataset files, or the reviewed demo. No job uploads training states, raw histories, or private materials. / GitHub 保存源代码、测试与评估记录；HF 仅发布已审核的推理产物、Gold 数据发布包或演示。

| GitHub | HF | Trusted Publisher workflow |
|---|---|---|
| chinese-internet-and-ict-reports-qa-dataset | datasets/TingshuoDong/chinese-internet-and-ict-reports-qa-dataset | publish-hf-dataset.yml |

Set HF Trusted Publisher claims to your GitHub repository, branch main, and the workflow filename above. Configure the target-specific GitHub repository variable named in the workflow only after reviewing the staged files and running the workflow manually with that variable unset. Manual dispatch validates only if the variable is unset. Once enabled, file changes on main publish only the staged allowlisted files and verify fresh downloads. No token storage or remote deletions. / 设置对应 Trusted Publisher（GitHub 仓库、main 分支、工作流文件名），先不设变量执行仅校验的手动工作流，然后仅为通过验收的目标打开其工作流声明的 GitHub 仓库变量。主分支限定文件更新自动同步；不保存令牌、不删除远端文件。

Existing public dataset: https://huggingface.co/datasets/TingshuoDong/chinese-internet-and-ict-reports-qa-dataset. Only current validated release files are refreshed; earlier Hub files are not automatically removed. Dataset cards and SHA256SUMS are unchanged in this GitHub patch. / 当前已公开数据集仅同步通过验证的活动发布文件，保留历史内容；本补丁不修改数据卡及校验清单。

Official docs: https://huggingface.co/docs/hub/trusted-publishers
