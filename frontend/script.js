// Chat Application JavaScript
const chatContainer = document.getElementById('chatContainer');
const chatForm = document.getElementById('chatForm');
const userInput = document.getElementById('userInput');
const sendButton = document.getElementById('sendButton');
const statusIndicator = document.getElementById('statusIndicator');

let conversationId = null;
let isProcessing = false;

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    checkHealth();
    setupEventListeners();
});

// Setup event listeners
function setupEventListeners() {
    chatForm.addEventListener('submit', handleSubmit);
    
    userInput.addEventListener('keydown', (e) => {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            chatForm.dispatchEvent(new Event('submit'));
        }
    });
    
    userInput.addEventListener('input', autoResize);
}

// Auto-resize textarea
function autoResize() {
    userInput.style.height = 'auto';
    userInput.style.height = userInput.scrollHeight + 'px';
}

// Check API health
async function checkHealth() {
    try {
        const response = await fetch('/health');
        const data = await response.json();
        
        if (data.status === 'healthy') {
            updateStatus('Ready', 'success');
        } else {
            updateStatus('Initializing...', 'warning');
        }
    } catch (error) {
        updateStatus('Offline', 'error');
        console.error('Health check failed:', error);
    }
}

// Update status indicator
function updateStatus(text, type) {
    const statusText = statusIndicator.querySelector('.status-text');
    const statusDot = statusIndicator.querySelector('.status-dot');
    
    statusText.textContent = text;
    
    const colors = {
        success: '#10b981',
        warning: '#f59e0b',
        error: '#ef4444'
    };
    
    statusDot.style.background = colors[type] || colors.success;
}

// Handle form submission
async function handleSubmit(e) {
    e.preventDefault();
    
    if (isProcessing || !userInput.value.trim()) {
        return;
    }
    
    const message = userInput.value.trim();
    userInput.value = '';
    autoResize();
    
    // Add user message
    addMessage(message, 'user');
    
    // Show loading
    const loadingId = showLoading();
    
    // Disable input
    setProcessing(true);
    
    try {
        const response = await fetch('/api/chat', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                message: message,
                conversation_id: conversationId
            })
        });
        
        if (!response.ok) {
            throw new Error('Failed to get response');
        }
        
        const data = await response.json();
        
        // Update conversation ID
        conversationId = data.conversation_id;
        
        // Remove loading
        removeLoading(loadingId);
        
        // Add assistant message
        addMessage(data.response, 'assistant', data.sources);
        
    } catch (error) {
        removeLoading(loadingId);
        addMessage('Sorry, I encountered an error. Please try again.', 'assistant');
        console.error('Chat error:', error);
        updateStatus('Error', 'error');
    } finally {
        setProcessing(false);
        userInput.focus();
    }
}

// Add message to chat
function addMessage(content, type, sources = null) {
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${type}-message`;
    
    const contentDiv = document.createElement('div');
    contentDiv.className = 'message-content';
    
    // Convert markdown-like formatting
    content = formatMessage(content);
    contentDiv.innerHTML = content;
    
    messageDiv.appendChild(contentDiv);
    
    // Add sources if available
    if (sources && sources.length > 0) {
        const sourcesDiv = createSourcesElement(sources);
        contentDiv.appendChild(sourcesDiv);
    }
    
    chatContainer.appendChild(messageDiv);
    scrollToBottom();
}

// Format message content
function formatMessage(text) {
    // Convert **bold** to <strong>
    text = text.replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>');
    
    // Convert *italic* to <em>
    text = text.replace(/\*(.+?)\*/g, '<em>$1</em>');
    
    // Convert `code` to <code>
    text = text.replace(/`(.+?)`/g, '<code>$1</code>');
    
    // Convert line breaks
    text = text.replace(/\n/g, '<br>');
    
    return text;
}

// Create sources element
function createSourcesElement(sources) {
    const sourcesDiv = document.createElement('div');
    sourcesDiv.className = 'sources';
    
    const title = document.createElement('div');
    title.className = 'sources-title';
    title.textContent = '📚 Sources:';
    sourcesDiv.appendChild(title);
    
    sources.forEach((source, index) => {
        const sourceItem = document.createElement('div');
        sourceItem.className = 'source-item';
        
        const badge = document.createElement('span');
        badge.className = 'source-badge';
        badge.textContent = index + 1;
        
        const text = document.createElement('span');
        text.textContent = `${source.filename} (Chunk ${source.chunk_id + 1}, Score: ${source.similarity})`;
        
        sourceItem.appendChild(badge);
        sourceItem.appendChild(text);
        sourcesDiv.appendChild(sourceItem);
    });
    
    return sourcesDiv;
}

// Show loading animation
function showLoading() {
    const loadingId = 'loading-' + Date.now();
    const messageDiv = document.createElement('div');
    messageDiv.className = 'message assistant-message';
    messageDiv.id = loadingId;
    
    const contentDiv = document.createElement('div');
    contentDiv.className = 'message-content';
    
    const loadingDiv = document.createElement('div');
    loadingDiv.className = 'loading';
    loadingDiv.innerHTML = `
        <div class="loading-dot"></div>
        <div class="loading-dot"></div>
        <div class="loading-dot"></div>
    `;
    
    contentDiv.appendChild(loadingDiv);
    messageDiv.appendChild(contentDiv);
    chatContainer.appendChild(messageDiv);
    scrollToBottom();
    
    return loadingId;
}

// Remove loading animation
function removeLoading(loadingId) {
    const loadingElement = document.getElementById(loadingId);
    if (loadingElement) {
        loadingElement.remove();
    }
}

// Set processing state
function setProcessing(processing) {
    isProcessing = processing;
    sendButton.disabled = processing;
    userInput.disabled = processing;
    
    if (processing) {
        updateStatus('Processing...', 'warning');
    } else {
        updateStatus('Ready', 'success');
    }
}

// Scroll to bottom
function scrollToBottom() {
    chatContainer.scrollTop = chatContainer.scrollHeight;
}
