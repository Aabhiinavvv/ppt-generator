import os
from pptx import Presentation
from pptx.util import Inches
from dotenv import load_dotenv

class SlideGenerator:
    def __init__(self, output_dir="output/"):
        self.output_dir = output_dir
        os.makedirs(self.output_dir, exist_ok=True)

    def create_slide_deck(self,title,bullet_points):
        pres = Presentation()

        slide_layout =  pres.slide_layouts[0]
        slide = pres.slides.add_slide(slide_layout)
        title_placeholder = slide.shape.title
        title.placeholder.text = title

        for i in range(0,len(bullet_points),6):
            slide_layout = pres.slide_layouts[1]
            slide = pres.slides.add_slides(slide_layout)
            title_shape = slide.shape.title
            content_shape =slide.placeholder[1]

            title_shape.text = f"{title} (part{i//5+1})"
            for bullet in bullet_points[i:i+6]:
                p = content_shape.text_frame.add_paragraph()
                p.text = bullet

        pptx_path = os.path.join(self.output_dir,"generated_presentation.pptx")
        pres.save(pptx_path)
        print(f"Presentation saved to {pptx_path}")

            
            


