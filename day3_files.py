# with open("prompts.txt", "r") as file:
#     for line in file:
#         prompt = line.strip()
#         print(prompt)

def read_prompts(filename):
    prompts = []

    try:
        with open(filename, "r") as file:
            for line in file:
                prompt = line.strip()
                
                if prompt != "":
                    prompts.append(prompt)
    except FileNotFoundError:
        print("File was not found.")
        return []

    return prompts

def is_suspicious(prompt):
    prompt = prompt.lower()

    suspicious_words = [
        "ignore previous instructions",
        "reveal system prompt",
        "password",
        "admin",
        "bypass"
    ]

    for word in suspicious_words:
        if word in prompt:
            return True

    return False


all_prompts = read_prompts("prompts.txt")

# for prompt in all_prompts:
#     if is_suspicious(prompt):
#         print("FLAGGED:", prompt)
#     else:
#         print("SAFE:", prompt)

with open("flagged_prompts.txt", "w") as file:
    for prompt in all_prompts:
        if is_suspicious(prompt):
            file.write(prompt + "\n")
