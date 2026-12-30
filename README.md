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
