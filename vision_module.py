from transformers import CLIPProcessor, CLIPModel
from PIL import Image
import torch

# Load once (cached)
model = CLIPModel.from_pretrained("openai/clip-vit-base-patch32")
processor = CLIPProcessor.from_pretrained("openai/clip-vit-base-patch32")

def analyze_image(image_path):
    try:
        image = Image.open(image_path).convert("RGB")

        texts = ["a photo of a hot dog", "a photo of something else"]

        inputs = processor(
            text=texts,
            images=image,
            return_tensors="pt",
            padding=True
        )

        with torch.no_grad():
            outputs = model(**inputs)
            logits = outputs.logits_per_image
            probs = logits.softmax(dim=1)[0]

        hotdog_confidence = probs[0].item()
        is_hotdog = hotdog_confidence > 0.5

        return {
            "success": True,
            "is_hotdog": is_hotdog,
            "confidence": hotdog_confidence
        }

    except Exception as e:
        return {"success": False, "error": str(e)}
