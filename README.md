# AI应用框架

基于LangChain 1.2.0、Qdrant向量库、Neo4j图库、本地部署大模型（Qwen2.5）和Embedding模型构建的基础AI应用框架。

## 技术栈

- **后端**：FastAPI框架
- **前端**：HTML5、CSS3、JavaScript
- **AI框架**：LangChain 1.2.0
- **向量数据库**：Qdrant
- **图数据库**：Neo4j
- **大模型**：Qwen2.5（本地部署）
- **Embedding模型**：BAAI/bge-large-zh-v1.5

## 项目结构

```
├── backend/             # 后端代码
│   ├── app/             # 应用模块
│   │   ├── api/         # API接口
│   │   ├── services/    # 服务层
│   │   │   ├── llm/     # 大模型服务
│   │   │   ├── vector/  # 向量存储服务
│   │   │   ├── graph/   # 图数据库服务
│   │   │   └── embedding/ # Embedding服务
│   │   ├── models/      # 数据模型
│   │   ├── schemas/     # 数据验证
│   │   └── utils/       # 工具函数
│   ├── config/          # 配置文件
│   ├── main.py          # 主应用文件
│   ├── requirements.txt # 依赖文件
│   └── .env             # 环境变量
├── frontend/            # 前端代码
│   ├── css/             # CSS样式
│   ├── js/              # JavaScript脚本
│   ├── assets/          # 静态资源
│   └── index.html       # 主页面
├── scripts/             # 脚本文件
│   ├── start_backend.sh # 启动后端服务
│   └── start_frontend.sh # 启动前端服务
└── docs/                # 文档
```

## 安装与运行

### 1. 环境准备

- Python 3.8+
- Qdrant向量数据库（运行在 localhost:6333）
- Neo4j图数据库（运行在 localhost:7687，用户名：neo4j，密码：password）
- Qwen2.5大模型（本地部署，API运行在 localhost:8000/v1）

### 2. 安装依赖

```bash
# 进入后端目录
cd backend

# 安装Python依赖
pip install -r requirements.txt
```

### 3. 启动服务

#### 启动后端服务

```bash
# 使用脚本启动
bash ../scripts/start_backend.sh

# 或直接运行
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

#### 启动前端服务

```bash
# 进入前端目录
cd frontend

# 使用脚本启动
bash ../scripts/start_frontend.sh

# 或直接运行
python -m http.server 3000
```

### 4. 访问应用

- 前端应用：http://localhost:3000
- 后端API文档：http://localhost:8000/docs

## 功能说明

### 1. 聊天功能

- 基于本地部署的Qwen2.5大模型
- 支持多轮对话
- 对话历史管理

### 2. 向量存储功能

- 基于Qdrant向量数据库
- 支持文档添加
- 支持相似性搜索

### 3. 图数据库功能

- 基于Neo4j图数据库
- 支持节点创建
- 支持Cypher查询执行

## 配置说明

环境变量配置文件：`backend/.env`

- `LLM_MODEL_NAME`：大模型名称
- `LLM_API_URL`：大模型API地址
- `QDRANT_URL`：Qdrant向量数据库地址
- `QDRANT_COLLECTION`：Qdrant集合名称
- `NEO4J_URI`：Neo4j图数据库地址
- `NEO4J_USER`：Neo4j用户名
- `NEO4J_PASSWORD`：Neo4j密码
- `EMBEDDING_MODEL`：Embedding模型名称

## 开发说明

- 后端API接口遵循RESTful设计规范
- 前端采用模块化设计，支持标签切换
- 服务层采用工厂模式管理实例
- 所有服务都支持依赖注入和单例模式

## 代码注释说明

项目中的核心文件都已添加详细的中文注释，便于理解和维护：

### 1. 主应用文件 (main.py)
- 添加了应用初始化、CORS配置和路由注册的注释
- 说明了应用启动和健康检查接口的功能

### 2. 配置文件 (settings.py)
- 添加了配置项说明和加载逻辑的注释
- 详细说明了各配置项的作用和默认值

### 3. API路由 (app/api/)
- 为所有API端点添加了功能描述和参数说明
- 包括聊天、向量存储和图数据库相关接口

### 4. 服务工厂 (service_factory.py)
- 添加了单例模式实现和服务管理的注释
- 说明了服务实例的创建和缓存机制

### 5. 大模型服务 (qwen_service.py)
- 添加了模型调用逻辑和参数说明
- 说明了本地Qwen模型的调用流程

### 6. Embedding服务 (embedding_service.py)
- 添加了文本向量化过程的注释
- 说明了嵌入向量的生成和使用方法

### 7. 向量存储服务
- **qdrant_service.py** - 添加了Qdrant向量数据库操作的注释
- **milvus_service.py** - 添加了Milvus向量数据库操作的注释
- 说明了向量存储的添加和搜索功能

### 8. 图数据库服务 (neo4j_service.py)
- 添加了图数据库操作和Cypher查询的注释
- 说明了节点创建、关系建立和查询执行的方法

## 注意事项

1. 确保Qdrant向量数据库已正确安装并运行
2. 确保Neo4j图数据库已正确安装并运行
3. 确保Qwen2.5大模型已正确部署并提供API接口
4. 在生产环境中，应修改环境变量中的默认密码
5. 前端服务在生产环境中应使用专业的Web服务器