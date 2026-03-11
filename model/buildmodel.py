from transformers import (
    AutoConfig,
    AutoModelForMaskedLM,
)


# def buildBERT(vocab_size):
#     vocab_size = vocab_size

#     config_kwargs = {
#         "cache_dir": None,
#         "revision": 'main',
#         "use_auth_token": None,
#         "hidden_dropout_prob": 0.2,
#         "vocab_size": vocab_size
#     }

#     # config = AutoConfig.from_pretrained('./bert_config/', **config_kwargs)

#     # config = AutoConfig.from_pretrained('../bert_config/', **config_kwargs)

#     config = AutoConfig.from_pretrained("bert-base-uncased", **config_kwargs)

#     model = AutoModelForMaskedLM.from_config(
#         config=config,
#     )
#     model.resize_token_embeddings(vocab_size)

#     return model




# import torch
# import os
# from transformers import BertForMaskedLM

# print("Building model folder...")

# # Load your trained model architecture
# model = BertForMaskedLM.from_pretrained("bert-base-uncased")

# # Create folder
# os.makedirs("saved_model", exist_ok=True)

# # Save dummy model for now (until training weights added)
# torch.save(model.state_dict(), "saved_model/model.pt")

# print("✅ model.pt created inside saved_model/")




# import torch
# import os
# from transformers import BertConfig, BertForMaskedLM

# print("Building URLBERT compatible model...")

# # URLBERT uses smaller vocab
# config = BertConfig(
#     vocab_size=1000,   # VERY IMPORTANT
#     hidden_size=768,
#     num_hidden_layers=12,
#     num_attention_heads=12,
#     intermediate_size=3072
# )

# model = BertForMaskedLM(config)

# os.makedirs("saved_model", exist_ok=True)
# torch.save(model.state_dict(), "saved_model/model.pt")

# print("✅ URLBERT compatible model.pt created")






import torch
from transformers import BertConfig, BertForMaskedLM

# This function is required by predictor.py
def buildBERT():

    config = BertConfig(
        vocab_size=1000,     # URLBERT vocab size
        hidden_size=768,
        num_hidden_layers=12,
        num_attention_heads=12,
        intermediate_size=3072
    )

    model = BertForMaskedLM(config)
    return model


# This part only runs when you manually execute buildmodel.py
if __name__ == "__main__":
    print("Building URLBERT compatible model...")

    model = buildBERT()

    import os
    os.makedirs("saved_model", exist_ok=True)
    torch.save(model.state_dict(), "saved_model/model.pt")

    print("✅ URLBERT compatible model.pt created")