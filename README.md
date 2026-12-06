# 禾选优品商城接口自动化测试实践

基于 Python、pytest、Requests、YAML、JsonPath 和 Allure 的商城接口自动化学习项目，覆盖用户管理、商品查询、订单提交、教学支付接口及订单状态查询。

## 项目来源与实践范围

原始框架来自《Python+Pytest搭建接口自动化框架》配套教学资料（课程页面作者：小浪_Coding / Famous Yuan）。本仓库用于记录个人环境配置、运行验证及后续学习改进，不将原始框架描述为独立从零开发。原有代码的权利和作者信息保持不变，本次整理未为原始代码另行指定许可证。

本仓库仅整理测试源码，不包含接口服务安装包、课程视频及其他课程附件。运行需要另外取得配套教学接口服务。

## 已验证的内容

- Windows、Python 3.10.6 虚拟环境下运行。
- 公共登录 fixture、token 提取与复用。
- YAML 参数化、请求构造、接口间数据传递。
- 商品列表 → 商品详情 → 提交订单 → 订单支付 → 查询订单状态。
- HTTP 状态码及业务响应字段断言，日志和 Allure 附件。
- 固定 pytest 8.3.5，解决原结果汇总代码与 pytest 9 的兼容问题。
- 原教学用例本次执行记录为 19 条通过；当前 Allure 页面为 18 个显示条目，原因与两条删除用例重复输入、相同 historyId 有关，见下方已知问题。

数据库断言工具虽存在于原框架，当前用例尚未验证订单落库一致性；MySQL 工具类使用 PyMySQL。本仓库没有宣称已完成 Jenkins/Linux 部署，也没有真实支付渠道联调记录。

## 目录结构

```text
base/                  单接口及业务场景的请求组织、数据提取
common/                YAML 读写、请求发送、断言、日志等工具
conf/                  公共配置与本地配置模板
data/loginName.yaml    本地教学服务登录样例
testcase/              单接口与业务场景测试
conftest.py            公共前置及结果汇总
pytest.ini             测试发现与执行配置
run.py                 执行入口
requirements.txt       主要依赖，固定已验证的 pytest/Allure 插件版本
requirements.lock.txt  本次 Python 3.10.6 环境的依赖快照
```

## 本地运行

在本仓库根目录打开 PowerShell：

```powershell
py -3.10 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.lock.txt
Copy-Item .\conf\config.ini.example .\conf\config.ini
```

如果没有安装 `py` 启动器，使用本机 Python 3.10 的 `python.exe` 替代第一条命令中的 `py -3.10`。

1. 启动配套教学接口服务，默认地址为 `http://127.0.0.1:8787`。
2. 根据实际服务修改 `conf/config.ini` 中的 `[api_envi] host`；测试服务不在本机时使用实际地址。
3. `data/loginName.yaml` 为课程本地教学账号样例。不同教学服务版本的账号如有区别，按实际账号修改；这里不存放真实业务账号。
4. 安装 Java 8 及兼容的 Allure 2 命令行工具。本次验证版本为 Allure 2.29.0，运行 `allure --version` 确认其可用。
5. 在 PyCharm 选择此项目 `.venv` 中的解释器，将工作目录设为仓库根目录，运行 `run.py`。

也可以直接执行：

```powershell
.\.venv\Scripts\python.exe run.py
```

仅执行测试并生成原始结果，不启动报告服务：

```powershell
.\.venv\Scripts\python.exe -m pytest ./testcase -v --alluredir=./report/temp --clean-alluredir --junitxml=./report/results.xml
allure serve ./report/temp
```

Allure Python 插件负责采集结果，Allure 命令行工具负责生成并展示页面，两者需要分别安装。`environment.xml` 是静态展示信息，需要按实际环境更新。

## 参数关联示例

YAML 中通过 `extract` / `extract_list` 配置 JsonPath，结果写入运行时生成的 `extract.yaml`。后续请求中的 `${get_extract_data(orderNumber)}` 等表达式由框架解析替换。

当前关联文件是共享文件，业务场景依赖前后顺序；暂不支持直接并发运行关联场景。

## 已知问题与后续改进

- 删除用户的“ID 不存在”和“ID 为空”两条原始样例使用了相同非空输入，待修正后核对请求日志及报告统计。
- 部分新增用户异常用例同时缺少有效 token，待按控制变量方式完善预期和输入。
- 待补充更严格的缺失字段断言、独立场景上下文、数据库一致性验证与 CI 实践。
- `run.py` 目前没有传播 pytest 返回码；自动构建接入前需要完善退出状态处理。
- 框架原有的其他数据库、邮件、Jenkins 等辅助工具不属于本次已验证范围。
- 原样例使用了 `pytest.mark.run`，当前环境未安装对应排序插件，会出现未知标记提示；该标记目前不提供执行顺序保证，需在完善依赖管理时处理。

## 上传整理说明

上传副本排除了虚拟环境、IDE 配置、缓存、运行日志、历史报告、运行时 token/Cookie、原本地配置和未使用的数据附件。提供脱敏配置模板；可选钉钉通知改为读取 `DINGTALK_WEBHOOK` 与 `DINGTALK_SECRET` 环境变量，默认关闭。

实际服务凭据和运行产生的数据保留在本地，不提交到仓库。
