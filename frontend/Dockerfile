# 基础镜像
FROM nginx:alpine

# 安装必要的工具
RUN apk add --no-cache curl jq

# 复制前端代码到nginx根目录
COPY . /usr/share/nginx/html

# 创建配置脚本
RUN echo '#!/bin/sh\n\
if [ -f /etc/nginx/external-config/config.json ]; then\n\
    API_BASE_URL=$(jq -r .API_BASE_URL /etc/nginx/external-config/config.json 2>/dev/null || echo "http://localhost:8000/api")\n\
    sed -i "s|const API_BASE_URL = .*|const API_BASE_URL = \"$API_BASE_URL\";|g" /usr/share/nginx/html/js/app.js\n\
fi\n\
nginx -g "daemon off;"\n' > /docker-entrypoint.sh && chmod +x /docker-entrypoint.sh

# 暴露端口
EXPOSE 80

# 启动命令
CMD ["/docker-entrypoint.sh"]