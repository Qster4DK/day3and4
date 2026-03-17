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

prompts = read_prompts("prompts.txt")

with open("scan_results.txt", "w") as output_file:
    for prompt in prompts:
        if is_suspicious(prompt):
            result = "FLAGGED: " + prompt
        else:
            result = "SAFE: " + prompt

        print(result)
        output_file.write(result + "\n")
