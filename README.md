# 盛世云图 - 云渲染客户端

<div align="center">

🎨 **专业的云渲染桌面客户端** 🖥️

基于 PyQt6 构建的现代化渲染农场管理工具

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![PyQt6](https://img.shields.io/badge/PyQt6-6.6+-green.svg)](https://www.riverbankcomputing.com/software/pyqt/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

</div>

---

## ✨ 功能特性

### 📊 渲染管理
- ✅ **作业管理** - 查看、启动、停止、删除渲染作业
- ✅ **实时监控** - 渲染进度、状态、时间、费用实时追踪
- ✅ **批量操作** - 多选支持、批量下载、批量删除
- ✅ **详情查看** - 双击查看作业详细信息和帧列表

### 📤 上传下载
- ✅ **拖拽上传** - 支持拖拽场景文件到分析列表
- ✅ **上传追踪** - 实时查看上传进度和状态
- ✅ **智能下载** - 自动下载、手动下载、选择性下载
- ✅ **优先级管理** - 调整上传/下载优先级

### ⚙️ 系统设置
- ✅ **软件配置** - Maya/3ds Max/UE/Blender等软件插件管理
- ✅ **通用设置** - 启动、托盘、缓存配置
- ✅ **下载设置** - 路径、策略、自动下载
- ✅ **网络设置** - 速度限制、代理配置

### 🎨 界面设计
- ✅ **现代UI** - 黑色主题、SVG图标、流畅动画
- ✅ **响应式** - 自适应布局、高DPI支持
- ✅ **易用性** - 右键菜单、快捷键、搜索过滤

---

## 🚀 快速开始

### 环境要求

- **Python** 3.10 或更高版本
- **操作系统** macOS / Linux / Windows
- **uv** 包管理器 (推荐)

### 安装依赖

```bash
# 克隆项目
cd maya_pyqt

# 安装uv (如果没有)
curl -LsSf https://astral.sh/uv/install.sh | sh

# 安装依赖
uv sync
```

### 运行应用

#### 方法1: 使用启动脚本 (推荐)

```bash
./run.sh
```

#### 方法2: 使用uv

```bash
uv run python run_app.py
```

#### 方法3: 直接运行

```bash
source .venv/bin/activate  # 激活虚拟环境
python run_app.py
```

---

## 📖 使用指南

### 主要页面

#### 1. 渲染作业 (`/jobs`)

查看和管理所有渲染任务

- **查看列表**: 场景名、作业ID、状态、进度、帧范围
- **右键操作**:
  - 🔄 刷新作业
  - ▶️ 开始/停止作业
  - ⚡ 全速渲染
  - 🔁 重新提交
  - 🖥️ 修改渲染机型
  - 📥 开始下载
  - 👁️ 查看详情
  - 🗑️ 删除作业
- **双击**: 打开作业详情对话框
- **筛选**: 时间范围、状态、搜索

#### 2. 分析列表 (`/analysis`)

上传场景文件进行预分析

- **拖拽上传**: 将场景文件拖到窗口中
- **查看分析**: 场景信息、项目、制作人、开始时间

#### 3. 我的上传 (`/uploads`)

跟踪上传任务进度

- **查看进度**: 速度、进度、校验进度
- **搜索**: 支持作业号/场景名/层名搜索

#### 4. 我的下载 (`/downloads`)

管理下载任务

- **下载控制**: 开始、暂停、继续
- **打开目录**: 快速访问下载文件
- **优先级**: 调整下载优先级
- **时间筛选**: 最近一周、一个月等

### 顶部功能栏

| 功能 | 说明 |
|------|------|
| **GPU区域** | 选择GPU 1/2/3 区 |
| **用户菜单** | 个人资料、费用、子账号、认证、安全 |
| **首充专享** | 充值优惠入口 |
| **在线客服** | 联系客服支持 |
| **通知** | 查看系统通知 |
| **设置** | 打开系统设置 |

### 系统设置

点击右上角⚙️图标打开设置:

1. **通用设置**
   - ☑️ 开机自动启动
   - ☑️ 启动时自动登录
   - 📁 缓存路径和大小限制

2. **软件插件配置**
   - 🎨 Maya/3ds Max/Houdini/Cinema 4D
   - 🔌 插件版本管理
   - ➕ 添加自定义配置

3. **下载设置**
   - ⚡ 提交后自动下载
   - 📂 默认下载路径
   - 📋 下载策略选择

4. **网络设置**
   - 📶 上传速度限制
   - 📶 下载速度限制

---

## 🏗️ 项目结构

```
maya_pyqt/
├── src/
│   ├── models/              # 数据模型
│   │   ├── job.py
│   │   └── user.py
│   ├── services/            # 业务逻辑
│   │   ├── api_client.py
│   │   └── file_service.py
│   ├── router/              # 路由系统
│   │   ├── router.py
│   │   └── routes.py
│   ├── utils/               # 工具类
│   │   ├── config.py
│   │   └── icon_helper.py
│   └── views/               # 视图层
│       ├── components/      # 可复用组件
│       │   ├── data_table.py
│       │   ├── search_bar.py
│       │   ├── top_bar.py
│       │   └── icon_sidebar.py
│       ├── dialogs/         # 对话框
│       │   ├── settings_dialog.py
│       │   ├── job_detail_dialog.py
│       │   └── plugin_config_dialog.py
│       └── screens/         # 页面
│           ├── main_window.py
│           ├── render_jobs_screen.py
│           ├── analysis_screen.py
│           ├── my_uploads_screen.py
│           └── my_downloads_screen.py
├── resources/
│   └── icons/               # SVG图标
│       ├── render.svg
│       ├── upload.svg
│       └── ...
├── tests/                   # 测试文件
├── run_app.py              # 应用入口
├── run.sh                  # 启动脚本
└── pyproject.toml          # 项目配置
```

---

## 🔧 技术栈

- **UI框架**: PyQt6
- **Python**: 3.10+
- **包管理**: uv
- **HTTP客户端**: requests
- **图标**: SVG (动态颜色支持)

---

## 📝 开发指南

### 添加新页面

1. 在 `src/views/screens/` 创建页面文件:

```python
from src.views.base_view import BaseView

class MyNewScreen(BaseView):
    def on_init(self) -> None:
        # 初始化UI
        pass
```

2. 在 `src/router/routes.py` 注册路由:

```python
router.register("/my-route", MyNewScreen)
```

3. 更新导航菜单

### 自定义样式

全局样式在 `run_app.py` 中定义:

```python
app.setStyleSheet("""
    QWidget {
        background-color: #1a1a1a;
        color: #e0e0e0;
    }
""")
```

### 运行测试

```bash
uv run pytest
```

---

## 🐛 常见问题

### Q: 启动失败: ModuleNotFoundError

**A:** 运行 `uv sync` 重新安装依赖

### Q: 图标不显示

**A:** 确保 `resources/icons/` 目录包含所有SVG文件

### Q: macOS权限问题

**A:** 第一次运行可能需要在系统设置中授予权限

---

## 📄 许可证

MIT License

---

## 🙏 致谢

- PyQt6 团队
- uv 包管理器
- 所有贡献者

---

<div align="center">

**盛世云图** - 让渲染更简单 🚀

[报告问题](https://github.com/example/issues) · [功能请求](https://github.com/example/issues) · [文档](USAGE.md)

</div>
