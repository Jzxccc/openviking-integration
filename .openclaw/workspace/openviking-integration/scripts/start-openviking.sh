#!/bin/bash
# OpenViking 一键启动脚本
# 自动启动 AGFS 服务和 OpenViking 服务

set -e

CONFIG_FILE="${HOME}/.openviking/ov.conf"
AGFS_CONFIG="${HOME}/.openviking/data/.agfs/config.yaml"
AGFS_PORT=1834
OV_PORT=1933

echo "🦐 OpenViking 启动脚本"
echo "===================="

# 检查配置文件
if [ ! -f "$CONFIG_FILE" ]; then
    echo "❌ 配置文件不存在：$CONFIG_FILE"
    exit 1
fi

# 检查 AGFS 是否已经在运行
if curl -s http://localhost:$AGFS_PORT/api/v1/health > /dev/null 2>&1; then
    echo "✅ AGFS 已在端口 $AGFS_PORT 运行"
else
    echo "🔄 启动 AGFS 服务..."
    
    # 创建 AGFS 配置目录
    mkdir -p "$(dirname $AGFS_CONFIG)"
    
    # 创建 AGFS 配置
    cat > "$AGFS_CONFIG" << 'EOF'
plugins:
  localfs:
    config:
      local_dir: /home/chaser/.openviking/data/viking
    enabled: true
    path: /local
  queuefs:
    config:
      backend: memory
    enabled: true
    path: /queue
  serverinfofs:
    config:
      version: 1.0.0
    enabled: true
    path: /serverinfo
server:
  address: :1834
  log_level: warn
EOF
    
    # 启动 AGFS
    cd "$(dirname $AGFS_CONFIG)"
    nohup ~/.local/lib/python3.12/site-packages/openviking/bin/agfs-server \
        -c "$AGFS_CONFIG" \
        -addr ":$AGFS_PORT" \
        > /tmp/agfs.log 2>&1 &
    AGFS_PID=$!
    
    # 等待 AGFS 启动
    for i in {1..10}; do
        if curl -s http://localhost:$AGFS_PORT/api/v1/health > /dev/null 2>&1; then
            echo "✅ AGFS 启动成功 (PID: $AGFS_PID)"
            break
        fi
        sleep 1
    done
    
    if ! curl -s http://localhost:$AGFS_PORT/api/v1/health > /dev/null 2>&1; then
        echo "❌ AGFS 启动失败，查看日志：/tmp/agfs.log"
        exit 1
    fi
fi

# 创建必要的目录结构
echo "📁 创建目录结构..."
curl -s "http://localhost:$AGFS_PORT/api/v1/directories?path=/local/default&mode=755" -X POST > /dev/null 2>&1 || true
curl -s "http://localhost:$AGFS_PORT/api/v1/directories?path=/local/default/user&mode=755" -X POST > /dev/null 2>&1 || true
curl -s "http://localhost:$AGFS_PORT/api/v1/directories?path=/local/default/session&mode=755" -X POST > /dev/null 2>&1 || true

# 检查 OpenViking 是否已经在运行
if curl -s http://localhost:$OV_PORT/health > /dev/null 2>&1; then
    echo "✅ OpenViking 已在端口 $OV_PORT 运行"
else
    echo "🔄 启动 OpenViking 服务..."
    
    # 启动 OpenViking
    nohup python3 -m openviking serve \
        --host 127.0.0.1 \
        --port $OV_PORT \
        --config "$CONFIG_FILE" \
        > /tmp/openviking.log 2>&1 &
    OV_PID=$!
    
    # 等待 OpenViking 启动
    for i in {1..15}; do
        if curl -s http://localhost:$OV_PORT/health > /dev/null 2>&1; then
            echo "✅ OpenViking 启动成功 (PID: $OV_PID)"
            break
        fi
        sleep 1
    done
    
    if ! curl -s http://localhost:$OV_PORT/health > /dev/null 2>&1; then
        echo "❌ OpenViking 启动失败，查看日志：/tmp/openviking.log"
        tail -20 /tmp/openviking.log
        exit 1
    fi
fi

echo ""
echo "🎉 OpenViking 服务已就绪！"
echo ""
echo "📊 服务地址:"
echo "   - OpenViking API: http://127.0.0.1:$OV_PORT"
echo "   - AGFS API:       http://127.0.0.1:$AGFS_PORT"
echo ""
echo "📝 日志文件:"
echo "   - OpenViking: /tmp/openviking.log"
echo "   - AGFS:       /tmp/agfs.log"
echo ""
echo "🔍 健康检查:"
echo "   curl http://127.0.0.1:$OV_PORT/health"
echo ""
