# UV 安装教程

UV 是一个超快的 Python 包安装器和解析器，由 Astral 开发，旨在替代 pip 和 pip-tools，提供显著的性能提升。

## 官方安装方式

### 1. 使用 curl + sh（推荐）

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

安装完成后，将 UV 添加到 PATH：

```bash
$HOME/.cargo/bin/uv  # Linux/macOS
%USERPROFILE%\.cargo\bin\uv  # Windows
```

或运行安装脚本后自动配置的路径。

### 2. 使用 pip（可选）

```bash
pip install uv
```

> 注意：通过 pip 安装的 UV 可能不如官方二进制版本快，因为缺少某些优化。

### 3. 使用 Homebrew（macOS / Linux）

```bash
brew install uv
```

### 4. 使用 winget（Windows）

```bash
winget install --id Astral.uv
```

## 验证安装

```bash
uv --version
```

应输出类似：
```
uv 0.5.0
```

## 基本使用示例

- 安装包：
  ```bash
  uv pip install requests
  ```

- 创建虚拟环境：
  ```bash
  uv venv .venv
  ```

- 激活虚拟环境（Linux/macOS）：
  ```bash
  source .venv/bin/activate
  ```

- 激活虚拟环境（Windows PowerShell）：
  ```powershell
  .venv\Scripts\Activate.ps1
  ```

更多详情请参考官方文档：https://astral.sh/uv/