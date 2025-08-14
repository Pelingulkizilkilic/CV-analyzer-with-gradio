import gradio as gr
import matplotlib.pyplot as plt
from file_processor import FileProcessor
from job_analyzer import JobAnalyzer


def create_chart(score):
    plt.figure(figsize=(6, 3))
    color = '#4CAF50' if score >= 70 else '#FFC107' if score >= 40 else '#F44336'
    plt.barh(['Skill Match'], [score], color=color)
    plt.xlim(0, 100)
    plt.title('CV - Job Requirements Compatibility Score')
    plt.text(score / 2, 0, f"%{score}", ha='center', va='center', color='white',
             fontsize=12, fontweight='bold')
    plt.savefig('score.png', bbox_inches='tight', dpi=100)
    plt.close()


def analyze_cv(cv_file, job_description):
    try:
        # Read CV file
        cv_text = FileProcessor.read_file(cv_file.name)

        # Analyze
        analyzer = JobAnalyzer()
        result = analyzer.analyze(job_description, cv_text)

        # Create chart
        create_chart(result['score'])

        return result['analysis'], "score.png"

    except Exception as e:
        return f"Error occurred: {str(e)}", None


def create_interface():
    with gr.Blocks(title="CV Skill Analysis Tool") as interface:
        gr.Markdown("# 📄 CV Skill Analysis Tool")

        with gr.Row():
            with gr.Column():
                cv_file = gr.File(label="Upload CV File (PDF, DOCX, TXT)",
                                  file_types=[".pdf", ".docx", ".txt"])
                job_description = gr.Textbox(label="Job Description (Optional)",
                                             value="Python, SQL, Teamwork",
                                             lines=8)
                analyze_btn = gr.Button("ANALYZE SKILLS", variant="primary")

            with gr.Column():
                results = gr.Textbox(label="Analysis Results", interactive=False, lines=20)
                chart = gr.Image(label="Compatibility Score", interactive=False)

        analyze_btn.click(
            fn=analyze_cv,
            inputs=[cv_file, job_description],
            outputs=[results, chart]
        )

    return interface