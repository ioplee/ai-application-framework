// API基础URL
const API_BASE_URL = 'http://localhost:8000/api';

// 页面加载完成后执行
document.addEventListener('DOMContentLoaded', function() {
    // 初始化标签切换
    initTabSwitching();
    
    // 初始化聊天功能
    initChat();
    
    // 初始化向量存储功能
    initVectorStore();
    
    // 初始化图数据库功能
    initGraphDatabase();
});

// 初始化标签切换
function initTabSwitching() {
    const navBtns = document.querySelectorAll('.nav-btn');
    const tabContents = document.querySelectorAll('.tab-content');
    
    navBtns.forEach(btn => {
        btn.addEventListener('click', function() {
            const tab = this.getAttribute('data-tab');
            
            // 更新导航按钮状态
            navBtns.forEach(b => b.classList.remove('active'));
            this.classList.add('active');
            
            // 更新标签内容显示
            tabContents.forEach(content => {
                content.classList.remove('active');
                if (content.id === tab) {
                    content.classList.add('active');
                }
            });
        });
    });
}

// 初始化聊天功能
function initChat() {
    const chatMessage = document.getElementById('chatMessage');
    const sendMessage = document.getElementById('sendMessage');
    const chatHistory = document.getElementById('chatHistory');
    
    let chatHistoryData = [];
    
    // 发送消息
    sendMessage.addEventListener('click', async function() {
        const message = chatMessage.value.trim();
        if (!message) return;
        
        // 添加用户消息到历史记录
        addChatMessage('user', message);
        chatMessage.value = '';
        
        try {
            // 调用API
            const response = await fetch(`${API_BASE_URL}/chat/completions`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    message: message,
                    history: chatHistoryData
                })
            });
            
            if (!response.ok) {
                throw new Error('API请求失败');
            }
            
            const data = await response.json();
            
            // 添加助手消息到历史记录
            addChatMessage('assistant', data.response);
            
            // 更新历史记录
            chatHistoryData = data.history;
        } catch (error) {
            addChatMessage('assistant', `错误: ${error.message}`);
        }
    });
    
    // 按Enter键发送消息
    chatMessage.addEventListener('keypress', function(e) {
        if (e.key === 'Enter') {
            sendMessage.click();
        }
    });
    
    // 添加聊天消息到界面
    function addChatMessage(type, content) {
        const messageDiv = document.createElement('div');
        messageDiv.className = `chat-message ${type}`;
        messageDiv.textContent = content;
        chatHistory.appendChild(messageDiv);
        chatHistory.scrollTop = chatHistory.scrollHeight;
    }
}

// 初始化向量存储功能
function initVectorStore() {
    const documentContent = document.getElementById('documentContent');
    const documentMetadata = document.getElementById('documentMetadata');
    const addDocument = document.getElementById('addDocument');
    const searchQuery = document.getElementById('searchQuery');
    const searchK = document.getElementById('searchK');
    const searchDocument = document.getElementById('searchDocument');
    const searchResults = document.getElementById('searchResults');
    
    // 添加文档
    addDocument.addEventListener('click', async function() {
        const content = documentContent.value.trim();
        if (!content) return;
        
        let metadata = {};
        try {
            metadata = documentMetadata.value.trim() ? JSON.parse(documentMetadata.value) : {};
        } catch (e) {
            alert('元数据格式错误，请输入有效的JSON');
            return;
        }
        
        try {
            const response = await fetch(`${API_BASE_URL}/vector/add`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify([{
                    content: content,
                    metadata: metadata
                }])
            });
            
            if (!response.ok) {
                throw new Error('API请求失败');
            }
            
            const data = await response.json();
            alert(`文档添加成功，ID: ${data[0]}`);
            documentContent.value = '';
            documentMetadata.value = '';
        } catch (error) {
            alert(`错误: ${error.message}`);
        }
    });
    
    // 搜索文档
    searchDocument.addEventListener('click', async function() {
        const query = searchQuery.value.trim();
        if (!query) return;
        
        const k = parseInt(searchK.value);
        
        try {
            const response = await fetch(`${API_BASE_URL}/vector/search`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    query: query,
                    k: k
                })
            });
            
            if (!response.ok) {
                throw new Error('API请求失败');
            }
            
            const data = await response.json();
            
            // 显示搜索结果
            searchResults.innerHTML = '';
            data.forEach((result, index) => {
                const resultDiv = document.createElement('div');
                resultDiv.className = 'result-item';
                resultDiv.innerHTML = `
                    <h4>结果 ${index + 1}</h4>
                    <p>${result.content}</p>
                    <p><small>元数据: ${JSON.stringify(result.metadata)}</small></p>
                `;
                searchResults.appendChild(resultDiv);
            });
        } catch (error) {
            alert(`错误: ${error.message}`);
        }
    });
}

// 初始化图数据库功能
function initGraphDatabase() {
    const nodeLabel = document.getElementById('nodeLabel');
    const nodeProperties = document.getElementById('nodeProperties');
    const createNode = document.getElementById('createNode');
    const cypherQuery = document.getElementById('cypherQuery');
    const executeQuery = document.getElementById('executeQuery');
    const queryResults = document.getElementById('queryResults');
    
    // 创建节点
    createNode.addEventListener('click', async function() {
        const label = nodeLabel.value.trim();
        if (!label) return;
        
        let properties = {};
        try {
            properties = nodeProperties.value.trim() ? JSON.parse(nodeProperties.value) : {};
        } catch (e) {
            alert('属性格式错误，请输入有效的JSON');
            return;
        }
        
        try {
            const response = await fetch(`${API_BASE_URL}/graph/node`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    label: label,
                    properties: properties
                })
            });
            
            if (!response.ok) {
                throw new Error('API请求失败');
            }
            
            const data = await response.json();
            alert(`节点创建成功`);
            nodeLabel.value = '';
            nodeProperties.value = '';
        } catch (error) {
            alert(`错误: ${error.message}`);
        }
    });
    
    // 执行Cypher查询
    executeQuery.addEventListener('click', async function() {
        const query = cypherQuery.value.trim();
        if (!query) return;
        
        try {
            const response = await fetch(`${API_BASE_URL}/graph/query`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    query: query
                })
            });
            
            if (!response.ok) {
                throw new Error('API请求失败');
            }
            
            const data = await response.json();
            
            // 显示查询结果
            queryResults.innerHTML = '';
            data.forEach((result, index) => {
                const resultDiv = document.createElement('div');
                resultDiv.className = 'result-item';
                resultDiv.innerHTML = `
                    <h4>结果 ${index + 1}</h4>
                    <pre>${JSON.stringify(result, null, 2)}</pre>
                `;
                queryResults.appendChild(resultDiv);
            });
        } catch (error) {
            alert(`错误: ${error.message}`);
        }
    });
}