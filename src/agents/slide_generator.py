import os
from pptx import Presentation


class SlideGenerator:

    def __init__(self, output_dir="output/"):
        self.output_dir = output_dir
        os.makedirs(self.output_dir, exist_ok=True)

    def create_slide_deck(self, title, bullet_points):

        # Create a new PowerPoint
        pres = Presentation()

        # -------------------------
        # Title slide
        # -------------------------

        slide_layout = pres.slide_layouts[0]

        slide = pres.slides.add_slide(slide_layout)

        title_placeholder = slide.shapes.title
        title_placeholder.text = title

        # -------------------------
        # Content slides
        # -------------------------

        for i in range(0, len(bullet_points), 6):

            slide_layout = pres.slide_layouts[1]

            slide = pres.slides.add_slide(slide_layout)

            title_shape = slide.shapes.title
            content_shape = slide.placeholders[1]

            title_shape.text = f"{title} (Part {i // 6 + 1})"

            text_frame = content_shape.text_frame
            text_frame.clear()

            for bullet in bullet_points[i:i + 6]:

                p = text_frame.add_paragraph()
                p.text = bullet
                p.level = 0

        # -------------------------
        # Save presentation
        # -------------------------

        pptx_path = os.path.join(
            self.output_dir,
            "generated_presentation.pptx"
        )

        pres.save(pptx_path)

        print(f"Presentation saved to {pptx_path}")


if __name__ == "__main__":

    sample_title = "Artificial Intelligence in Business"

    sample_points = [
        "AI is changing how organizations operate.",
        "Businesses are adopting AI for automation.",
        "AI improves customer support.",
        "AI helps with forecasting.",
        "AI supports data-driven decision-making.",
        "Automation reduces repetitive manual work.",
        "Customer service becomes faster and more personalized.",
        "Analytics discovers trends and patterns.",
        "Forecasting supports planning and resource allocation."
    ]

    slide_generator = SlideGenerator()

    slide_generator.create_slide_deck(
        sample_title,
        sample_points
    ) 