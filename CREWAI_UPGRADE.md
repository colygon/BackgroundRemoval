# CrewAI Upgrade - Agent 49

## Overview

This upgrade transforms the Background Removal App into an AI-powered multi-agent system using CrewAI. The application now features three specialized AI agents that collaborate to analyze, process, and optimize images with intelligent decision-making.

## Agent 49 Architecture

### The Three Agents

#### 1. Image Analysis Agent
- **Role**: Image Analysis Specialist
- **Responsibilities**:
  - Analyze image properties (dimensions, format, file size)
  - Assess image complexity
  - Provide processing recommendations
  - Guide strategy for optimal background removal

#### 2. Background Removal Agent
- **Role**: Background Removal Specialist
- **Responsibilities**:
  - Execute background removal using AI models
  - Handle complex edges and fine details
  - Preserve subject integrity
  - Manage transparent and semi-transparent areas

#### 3. Image Optimization Agent
- **Role**: Image Optimization Specialist
- **Responsibilities**:
  - Post-process images for quality
  - Optimize file size while maintaining quality
  - Apply edge refinements
  - Ensure production-ready output

### Workflow Process

The agents work in a **sequential process**:

1. **Analysis Phase**: Image Analysis Agent examines the uploaded image
2. **Processing Phase**: Background Removal Agent removes the background
3. **Optimization Phase**: Image Optimization Agent enhances the final result

## New Features

### 1. Dual Processing Modes

- **Quick Mode**: Fast background removal (1-3 seconds)
  - Uses direct rembg processing
  - No API key required
  - Ideal for simple use cases

- **AI Agent Mode**: Intelligent multi-agent processing (10-30 seconds)
  - Three AI agents collaborate
  - Detailed analysis and insights
  - Optimized results
  - Requires OpenAI API key

### 2. Custom Tools

Each agent has specialized tools:

- **ImageAnalysisTool**: Comprehensive image analysis
- **BackgroundRemovalTool**: Advanced background removal
- **ImageOptimizationTool**: Professional optimization

### 3. Enhanced UI

- Mode selector for Quick/AI Agent processing
- Real-time agent insights display
- Detailed progress tracking
- Agent collaboration visualization

## Installation

### Prerequisites

- Python 3.8+
- OpenAI API key (for AI Agent Mode)

### Setup Instructions

1. **Clone the repository**
```bash
git clone https://github.com/[your-username]/backgroundremoval.git
cd backgroundremoval
git checkout crewai-upgrade
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Configure environment**
```bash
cp .env.example .env
# Edit .env and add your OpenAI API key
```

### Environment Variables

Create a `.env` file with:
```
OPENAI_API_KEY=your_openai_api_key_here
```

## Usage

### Web Interface (Streamlit)

#### Original Version
```bash
streamlit run bg_remove.py
```

#### CrewAI Enhanced Version
```bash
streamlit run bg_remove_crewai.py
```

### Command Line (CrewAI Only)

Process images directly with the crew:
```bash
python crew.py
```

Or use programmatically:
```python
from crew import BackgroundRemovalCrew

crew = BackgroundRemovalCrew()
result = crew.process_image("path/to/image.jpg")
print(result)
```

## File Structure

```
bgremoval-agent49/
├── agents.py                 # Agent definitions
├── tasks.py                  # Task configurations
├── tools.py                  # Custom agent tools
├── crew.py                   # Main crew orchestration
├── bg_remove.py              # Original Streamlit app
├── bg_remove_crewai.py       # Enhanced CrewAI Streamlit app
├── requirements.txt          # Updated dependencies
├── .env.example              # Environment template
├── CREWAI_UPGRADE.md         # This file
└── README.md                 # Original README
```

## Dependencies

### New Dependencies

- **crewai>=0.86.0**: Multi-agent orchestration framework
- **langchain-openai>=0.3.0**: OpenAI integration for agents
- **crewai-tools>=0.17.0**: Custom tool framework
- **python-dotenv>=1.0.0**: Environment variable management

### Existing Dependencies

- rembg==2.0.55
- Pillow==11.1.0
- streamlit==1.42.2

## Technical Details

### Agent Configuration

Each agent is configured with:
- **Role**: Specialized expertise area
- **Goal**: Specific objective
- **Backstory**: Context for decision-making
- **Tools**: Custom capabilities
- **LLM**: Language model (default: gpt-4o-mini)

### Task Pipeline

Tasks are executed sequentially:
1. Analysis task receives image path
2. Removal task uses analysis insights
3. Optimization task refines the output

### Crew Process

The crew uses a **Sequential Process**:
- Agents execute tasks in order
- Each task builds on previous results
- Final output combines all agent work

## Performance Considerations

### Quick Mode
- Processing time: 1-3 seconds
- No API costs
- Standard quality

### AI Agent Mode
- Processing time: 10-30 seconds
- OpenAI API costs apply
- Enhanced quality with intelligent optimization
- Detailed insights and recommendations

## Examples

### Example 1: Basic Usage

```python
from crew import BackgroundRemovalCrew

# Initialize crew
crew = BackgroundRemovalCrew()

# Process image
result = crew.process_image("zebra.jpg")
print(result)
```

### Example 2: Custom Configuration

```python
from crew import BackgroundRemovalCrew

# Initialize with custom settings
crew = BackgroundRemovalCrew(
    model="gpt-4o",
    temperature=0.5
)

# Process with custom output path
result = crew.process_image(
    image_path="input.jpg",
    output_path="custom_output.png",
    max_dimension=3000
)
```

## Troubleshooting

### Issue: "OpenAI API key not found"
**Solution**: Ensure `.env` file exists with valid `OPENAI_API_KEY`

### Issue: "Module 'crewai' not found"
**Solution**: Install dependencies: `pip install -r requirements.txt`

### Issue: Slow processing in AI Agent Mode
**Solution**: This is normal. AI agents require LLM calls. Use Quick Mode for faster results.

### Issue: Out of memory errors
**Solution**: Images are auto-resized. If issues persist, reduce `max_dimension` parameter.

## Comparison: Original vs CrewAI

| Feature | Original | CrewAI Upgrade |
|---------|----------|----------------|
| Processing | Single-step | Multi-agent pipeline |
| Intelligence | Rule-based | AI-driven decisions |
| Analysis | None | Comprehensive image analysis |
| Optimization | Basic resize | Intelligent optimization |
| Insights | None | Detailed agent reports |
| Speed | Fast (1-3s) | Moderate (10-30s) in AI mode |
| Cost | Free | API costs in AI mode |
| Modes | Single | Dual (Quick + AI Agent) |

## Future Enhancements

Potential improvements for Agent 49:

1. **Additional Agents**
   - Quality assessment agent
   - Format conversion specialist
   - Batch processing coordinator

2. **Advanced Features**
   - Multiple background replacement options
   - Style transfer capabilities
   - Automatic subject detection and cropping
   - Batch processing support

3. **Performance**
   - Caching layer for agent decisions
   - Parallel task execution where possible
   - Model fine-tuning for faster inference

4. **Integration**
   - REST API for external applications
   - Cloud storage integration
   - Webhook notifications for completed jobs

## Credits

- **Original Project**: [tyler-simons/BackgroundRemoval](https://github.com/tyler-simons/backgroundremoval)
- **Background Removal**: [rembg library](https://github.com/danielgatis/rembg)
- **Multi-Agent Framework**: [CrewAI](https://www.crewai.com/)
- **Agent 49**: CrewAI Integration by Agent 49

## License

MIT License (same as original project)

## Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for bugs and feature requests.

---

**Agent 49** - Intelligent Image Processing with Multi-Agent Collaboration
