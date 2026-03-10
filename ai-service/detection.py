# # fake_claims=[
# #     "alients built the pyramids",
# #     "earth is flat",
# #     "5g causes covid"
# # ]


# # fake_claims = [
# #     "aliens built the pyramids",
# #     "earth is flat",
# #     "5g causes covid"
# # ]

# # def analyze_claim(text):

# #     text = text.lower()

# #     for claim in fake_claims:
# #         if claim in text:
# #             return {
# #                 "verdict": "Likely Fake",
# #                 "confidence": 0.9
# #             }

# #     return {
# #         "verdict": "Unknown",
# #         "confidence": 0.5
# #     }

# from sentence_transformers import SentenceTransformer,util 

# model=SentenceTransformer("all-MiniLM-L6-v2")

# fake_claims=[
#     "aliens built the pyramids",
#     "earth is flat",
#     "5g causes covid"
# ]

# fake_embeddings=model.encode(fake_claims, convert_to_tensor=True)

# def analyze_claim(text):
#     text=text.lower()

#     user_embedding=model.encode(text,convert_to_tensor=True)

#     similarities=util.cos_sim(user_embedding,fake_embeddings)
#     best_score=similarities.max().item()

#     if best_score>0.6:
#         return {
#             "verdict":"Likely Fake",
#             "confidence":round(best_score,2)
#         }

#     return {
#         "verdit":"Unknown",
#         "confidence":round(best_score,2)
#     }

from sentence_transformers import SentenceTransformer, util
import pandas as pd 

model=SentenceTransformer("all-MiniLM-L6-v2")

df=pd.read_csv("liar_dataset/train.tsv",sep="\t", header=None)

df.columns=[
    "id","label","statement","subject","speaker","speaker_job","state","party","barely_true","false","half_true","mostly_true","pants_fire","context"
]

fake_claims=df[df["label"].isin(["false","pants-fire"])]["statement"].tolist()

print("loaded fake claims: ",len(fake_claims))

fake_embeddings=model.encode(fake_claims, convert_to_tensor=True)

def analyze_claim(text):
    text_embedding=model.encode(text,convert_to_tensor=True)

    similarities=util.cos_sim(text_embedding, fake_embeddings)

    score=similarities.max().item()

    # print("Similarity score: ",score)
    best_idx = similarities.argmax().item()
    # print("Closest claim:", fake_claims[best_idx])
    # print("Score:", score)
    if score > 0.40:
        return {
            "verdict": "Likely Fake",
            "confidence":round(score*100, 2),
            "closest_claim":fake_claims[best_idx],
        }

    return {
        "verdict":"Unknown",
        "confidence": round(score*100, 2)
    }