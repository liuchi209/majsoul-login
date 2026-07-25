使用[GitHub Action](https://github.com/features/actions)+[Selenium](https://selenium.dev)实现雀魂每日5:00自动登录，完成“良好市民”成就。

## 功能特点

- **多账号支持**：支持配置多个账号自动依次登录。
- **全流程截图与错误诊断**：每次运行均自动捕获登录页面、凭据输入、登录完成及报错时的截图，可在 GitHub Actions 运行记录的 **Artifacts (产物)** 中直接下载查看。
- **性能与稳定性优化**：优化 Headless Chrome 启动参数（静音、禁用 GPU、隐藏 webdriver 特征），减少内存与 CPU 开销。
- **账号间风控缓冲**：多账号登录之间加入 30 秒冷却等待，降低触发 IP 频率限制风险。
- **Docker 支持**：提供 `Dockerfile` 与 `docker-compose.yml`，支持在独立 Linux 服务器上容器化部署运行。

---

## 使用方法 (GitHub Actions)

1. **Fork 本仓库**
2. 点击 **Settings -> Secrets and variables -> Actions -> New repository secret**，依次配置 `EMAIL`、`PASSWD`：
   - `EMAIL`: 雀魂邮箱账号，如有多个账户用空格分隔，例如 `acc1@gmail.com acc2@qq.com`
   - `PASSWD`: 雀魂密码，如有多个账户用空格分隔，与邮箱依次对应，例如 `pass1 pass2`
3. 先在 **Actions** 页面将 GitHub Action 启用，再选择对应的 workflow 启用。
4. **查看截图诊断**：
   在 GitHub Actions 每次运行结束后，可以在页面底部的 **Artifacts** 处下载 `majsoul-screenshots` 压缩包，查看账号登录过程的实时截图。

---

## Linux 服务器 / Docker 部署说明

如因 GitHub 公共 IP 被雀魂服务器防刷限制导致第二个账号登录失败，推荐在独立 Linux 服务器上使用 Docker 运行：

### 1. 构建 Docker 镜像
```bash
docker build -t majsoul-login .
```

### 2. 运行登录任务
```bash
docker run --rm -v $(pwd)/screenshots:/app/screenshots majsoul-login acc1@gmail.com acc2@qq.com pass1 pass2
```

### 3. 使用 docker-compose 运行
在 `docker-compose.yml` 中配置参数后运行：
```bash
docker-compose run --rm majsoul-login acc1@gmail.com acc2@qq.com pass1 pass2
```

结合 Linux `crontab` 定时任务，例如每天早晨 5:00 自动运行：
```bash
0 5 * * * cd /path/to/majsoul-login && docker run --rm -v $(pwd)/screenshots:/app/screenshots majsoul-login acc1@gmail.com acc2@qq.com pass1 pass2 >> /var/log/majsoul.log 2>&1
```
