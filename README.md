# security-lab
网络安全靶场与漏洞复现实验记录

## 实验环境
- Kali Linux
- Docker（容器化部署）
- DVWA (Damn Vulnerable Web Application)

## 漏洞复现记录

### 1. SQL 注入（Low）
- 输入 `1' or '1'='1`
- 返回全部 5 个用户信息（admin、Gordon、Hack、Pablo、Bob）
- 截图：`3.png`、`4.png`
- 修复建议：使用参数化查询/预编译语句

### 2. 反射型 XSS（Low）
- 输入 `<script>alert('xss')</script>`
- 页面成功弹窗
- 截图：`5.png`
- 修复建议：对用户输入进行 HTML 实体编码，设置 CSP

### 3. 文件上传漏洞（Low → Medium 绕过对比）
- **Low**：直接上传 `test.php` 成功，访问 `/hackable/uploads/test.php` 解析执行 `phpinfo()`
  - 截图：`6.png`、`7.png`
- **Medium**：上传 `test.php` 被拦截，提示仅允许 JPEG/PNG
  - 截图：`8.png`
- **绕过验证**：将文件名/类型改为 `.jpg` 后上传成功 `test.jpg`
  - 截图：`9.png`
- 修复建议：白名单校验扩展名 + 校验文件内容 MIME + 上传目录禁止执行脚本

### 4. Struts2 S2-045 远程代码执行（CVE-2017-5638）

- 环境：Vulhub / Struts2 2.3.30
- 漏洞原理：Content-Type 头中的 OGNL 表达式被服务器解析执行
- 验证方式：发送构造的 Content-Type 请求，响应头返回 `vulhub: 54289`（233*233）
- 截图：`10-s2-045.png`
- 修复建议：升级 Struts2 至安全版本（2.3.32 / 2.5.10.1 以上）

### 5. Python 多线程端口扫描脚本

- 使用 Python `socket` + `concurrent.futures` 实现多线程端口扫描
- 支持自定义目标 IP 和端口范围，超时 1 秒
- 代码文件：`port_scan.py`

### 6. Burp Suite 抓包与 SQL 注入重放

- 配置 Burp Suite Proxy 监听 127.0.0.1:8081
- 使用 Burp 内置浏览器访问 DVWA，拦截 SQL Injection 请求
- 将请求参数 `id=1` 修改为 `id=1'+or+'1'='1`，Forward 放行后返回全部 5 个用户
- 截图：`12-burp-intercept.png`、`13-burp-result.png`
