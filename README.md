# GPT-OSS Streamlit Chat Interface 🤖💭

**Experience GPT-OSS with an intuitive thinking interface - watch AI reasoning unfold in real-time on your local machine.**

## 🌟 What Makes This Special

**🏡 Complete Local Control**
- Run GPT-OSS entirely on your hardware via Ollama
- No internet required after initial setup
- Full data sovereignty and privacy

**🔍 Transparent AI Reasoning** 
- View the model's internal thought process before each response
- Collapsible thinking panels keep the interface clean
- Understand how the AI arrives at its conclusions

**⚡ Modern Chat Experience**
- Smooth streaming responses with real-time updates  
- Professional interface with branded logos
- Complete conversation history with preserved reasoning

**💡 Advanced Model Capabilities**
- GPT-OSS 20B parameter model with reasoning abilities
- Native thinking support built into the model architecture
- No additional prompting tricks needed

## 🚀 Getting Started

### System Requirements
- **Python**: 3.12+ 
- **RAM**: 16GB+ recommended for 20B model
- **Storage**: ~12GB for model weights
- **OS**: Linux, macOS, or Windows with WSL2

### Quick Installation

**Step 1: Install Ollama**
```bash
# Linux & macOS
curl -fsSL https://ollama.com/install.sh | sh

# Windows: Download from https://ollama.com/download/windows
```

**Step 2: Download GPT-OSS Model**
```bash
ollama pull gpt-oss:20b
```

**Step 3: Setup Python Environment**
```bash
# Clone or download the project files
git clone https://github.com/MANOJ21K/gpt-oss-streamlit-chat.git

# With uv (faster)
uv sync

# Or with pip
pip install -r requirements.txt
```

**Step 4: Launch the Application**
```bash
# Using uv
uv run streamlit run app.py

# Using pip
streamlit run app.py
```

Access your chat interface at **http://localhost:8501**

## 📁 Project Structure

```
gpt-oss-chat/
├── app.py              # Main Streamlit application
├── assets/             # Logo files
│   ├── openai.png     
│   └── ollama.png     
├── requirements.txt    # Python dependencies
├── pyproject.toml     # uv project configuration
└── README.md          # This file
```

## 🎯 Key Features Breakdown

### Thinking Visualization
- **Expandable Panels**: Click to reveal/hide reasoning process
- **Real-time Updates**: Watch thoughts develop during generation  
- **Preserved History**: All thinking processes saved in chat history

### Streaming Interface
- **Progressive Loading**: Responses appear as they're generated
- **Status Indicators**: Visual feedback during model processing
- **Error Handling**: Graceful fallbacks for connection issues

### Chat Management  
- **Session Persistence**: Conversations maintained during browser session
- **System Message**: Configurable initial instructions
- **Message Threading**: Clean conversation flow with role indicators


## 🔧 Troubleshooting

**Model Not Found**
```bash
# Verify model is installed
ollama list

# Reinstall if needed
ollama pull gpt-oss:20b
```

**Port Already in Use**
```bash
# Use different port
streamlit run app.py --server.port 8502
```

**Memory Issues**
- Reduce concurrent users
- Close other applications

**Logo Display Issues**
- Ensure `assets/` folder contains PNG files
- Check file permissions
- Verify base64 encoding works

## 🤝 Contributing

We welcome improvements! Areas for contribution:
- UI/UX enhancements
- Additional model support  
- Performance optimizations
- Documentation improvements

## 📄 License

This project is open source. See individual component licenses:
- Streamlit: Apache 2.0
- Ollama: MIT License
- GPT-OSS: Model-specific license

## 🙋‍♂️ Support

**Having Issues?**
1. Check Ollama is running: `ollama serve`
2. Verify model installation: `ollama list`  
3. Review console logs for errors
4. Ensure Python dependencies are installed

**Want to Contribute?**
- Fork the repository
- Create feature branch
- Submit pull request with clear description

---

*Built with ❤️ using Streamlit and Ollama - bringing advanced AI reasoning to your local machine.*