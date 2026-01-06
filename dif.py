!pip install diffusers transformers torch accelerate safetensors --quiet

from diffusers import StableDiffusionPipeline
import torch
from PIL import Image

model_id = runwaymlstable-diffusion-v1-5

pipe = StableDiffusionPipeline.from_pretrained(
    model_id,
    torch_dtype=torch.float16
).to(cuda)

pipe.safety_checker = None

def generate_image(prompt, num_inference_steps=50, guidance_scale=7.5)
    image = pipe(prompt, num_inference_steps=num_inference_steps, guidance_scale=guidance_scale).images[0]
    return image

prompt = A serene landscape with mountains, river, and sunset, digital art

image = generate_image(prompt)
image.show()
image.save(stable_diffusion_demo.png)
print(Image saved as stable_diffusion_demo.png)
