# Docker部署说明

本文档介绍如何使用Docker部署AI应用框架，支持外部配置文件自定义所有参数。

## 前提条件

- Docker Engine 19.03+
- Docker Compose 1.28+

## 部署步骤

### 1. 准备环境

确保Docker和Docker Compose已正确安装并运行。

```bash
# 检查Docker版本
docker --version

# 检查Docker Compose版本
docker-compose --version
```

### 2. 配置修改

项目根目录下的`config`文件夹包含了所有配置文件：

- **config/.env**：后端和服务配置
- **config/config.json**：前端配置

可以根据实际需求修改以下配置项：

#### 端口配置
- `BACKEND_PORT`：后端服务端口（默认：8000）
- `FRONTEND_PORT`：前端服务端口（默认：3000）
- `QDRANT_PORT`：Qdrant向量数据库端口（默认：6333）
- `MILVUS_PORT`：Milvus向量数据库端口（默认：19530）
- `MILVUS_HTTP_PORT`：Milvus HTTP端口（默认：9091）
- `NEO4J_HTTP_PORT`：图数据库HTTP端口（默认：7474）
- `NEO4J_BOLT_PORT`：图数据库Bolt端口（默认：7687）

#### 服务配置
- `VECTOR_DB_TYPE`：向量数据库类型（默认：qdrant，可选：milvus）
- `LLM_API_URL`：大模型API地址（默认：http://host.docker.internal:8000/v1）
- `QDRANT_URL`：Qdrant向量数据库地址（默认：http://qdrant:6333）
- `MILVUS_HOST`：Milvus向量数据库主机（默认：milvus）
- `MILVUS_PORT`：Milvus向量数据库端口（默认：19530）
- `NEO4J_URI`：图数据库地址（默认：bolt://neo4j:7687）
- `NEO4J_USER`：图数据库用户名（默认：neo4j）
- `NEO4J_PASSWORD`：图数据库密码（默认：password）
- `API_BASE_URL`：前端API基础地址（默认：http://localhost:8000/api）

### 3. 启动服务

在项目根目录执行以下命令：

```bash
# 启动所有服务
docker-compose up -d

# 查看服务状态
docker-compose ps
```

### 4. 访问应用

根据配置文件中的端口设置，访问以下地址：

- **前端应用**：http://localhost:{FRONTEND_PORT}
- **后端API文档**：http://localhost:{BACKEND_PORT}/docs
- **Qdrant控制台**：http://localhost:{QDRANT_PORT}/dashboard
- **Milvus控制台**：http://localhost:{MILVUS_HTTP_PORT}
- **Neo4j控制台**：http://localhost:{NEO4J_HTTP_PORT}

### 5. 停止服务

```bash
# 停止所有服务
docker-compose down

# 停止并移除所有数据卷
docker-compose down -v
```

## 服务说明

### 1. backend (FastAPI)
- **功能**：提供API接口，集成大模型、向量存储和图数据库服务
- **配置**：通过`config/.env`文件配置
- **环境变量**：支持通过环境变量覆盖配置

### 2. frontend (Nginx)
- **功能**：提供Web界面，与后端API交互
- **配置**：通过`config/config.json`文件配置
- **环境变量**：支持通过环境变量覆盖配置

### 3. qdrant (向量数据库)
- **功能**：存储和检索向量嵌入
- **数据持久化**：使用Docker卷持久化存储

### 4. milvus (向量数据库)
- **功能**：存储和检索向量嵌入
- **数据持久化**：使用Docker卷持久化存储

### 5. neo4j (图数据库)
- **功能**：存储和查询图数据
- **数据持久化**：使用Docker卷持久化存储

## 配置优先级

配置加载优先级（从高到低）：
1. Docker Compose环境变量
2. 外部配置文件（`config/`目录）
3. 容器内部默认配置

## 向量数据库选择

项目支持两种向量数据库：

### 使用Qdrant（默认）
1. 设置 `VECTOR_DB_TYPE=qdrant`
2. 确保Qdrant服务正常运行
3. 访问地址：http://localhost:{QDRANT_PORT}/dashboard

### 使用Milvus
1. 设置 `VECTOR_DB_TYPE=milvus`
2. 确保Milvus服务正常运行
3. 访问地址：http://localhost:{MILVUS_HTTP_PORT}

## 注意事项

1. **大模型部署**：
   - 默认配置使用宿主机上的大模型服务，需确保其运行在`http://localhost:8000/v1`
   - 如果大模型也在Docker中部署，需要修改`LLM_API_URL`为容器间可访问的地址

2. **网络配置**：
   - 所有服务在同一网络中运行，可通过服务名相互访问
   - 例如：后端服务可以通过`http://qdrant:6333`或`http://milvus:19530`访问向量数据库

3. **数据持久化**：
   - Qdrant、Milvus和Neo4j数据已配置为持久化存储
   - 即使容器重启，数据也会保留

4. **生产环境**：
   - 建议修改默认密码
   - 调整容器资源限制
   - 配置适当的网络隔离

5. **配置热更新**：
   - 修改配置文件后，需要重启服务才能生效：
     ```bash
     docker-compose up -d --force-recreate
     ```

## 示例配置

以下是一个完整的配置示例：

**config/.env**：
```env
# 应用配置
APP_NAME=AI Application Framework
APP_VERSION=1.0.0

# 端口配置
BACKEND_PORT=8000
FRONTEND_PORT=3000

# 向量数据库类型 (qdrant 或 milvus)
VECTOR_DB_TYPE=qdrant

# 模型配置
LLM_MODEL_NAME=qwen2.5
LLM_API_URL=http://host.docker.internal:8000/v1

# Qdrant配置
QDRANT_URL=http://qdrant:6333
QDRANT_COLLECTION=documents
QDRANT_PORT=6333

# Milvus配置
MILVUS_HOST=milvus
MILVUS_PORT=19530
MILVUS_COLLECTION=documents

# 图数据库配置
NEO4J_URI=bolt://neo4j:7687
NEO4J_USER=neo4j
NEO4J_PASSWORD=password
NEO4J_HTTP_PORT=7474

# API配置
API_BASE_URL=http://localhost:8000/api
```

**config/config.json**：
```json
{
  "API_BASE_URL": "http://localhost:8000/api"
}
```

## 故障排查

1. **服务启动失败**：
   - 检查Docker日志：`docker-compose logs {service_name}`
   - 确保端口未被占用
   - 检查配置文件格式是否正确

2. **API连接失败**：
   - 检查前端`API_BASE_URL`配置是否正确
   - 确保后端服务正常运行
   - 检查网络连接是否正常

3. **向量数据库连接失败**：
   - 检查`VECTOR_DB_TYPE`配置是否正确
   - 确保所选向量数据库服务正常运行
   - 验证向量数据库连接参数是否正确

4. **数据库连接失败**：
   - 检查数据库服务是否正常运行
   - 验证数据库连接参数是否正确
   - 查看数据库日志了解具体错误

项目现在已完全支持Qdrant和Milvus两种向量数据库，可通过修改`VECTOR_DB_TYPE`配置项在两者之间切换。