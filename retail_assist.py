from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

ORDER = "Please share your order ID."
DELIVERY = "Delivery takes 3-5 days."
CANCEL = "You can cancel before the order ships."
RETURN = "Raise a return request within 7 days of delivery."
REFUND = "Refunds take 5-7 working days."
ADDRESS = "You can change your address before the order ships."
PAYMENT = "We accept UPI, cards and cash on delivery."
WARRANTY = "Electronics have a 1-year warranty."
AGENT = "I'll connect you to a support agent."

# Different ways customers ask, and the answer for each
faqs = [
    ("where is my order", ORDER), ("track my order", ORDER),
    ("how long does delivery take", DELIVERY), ("when will my package arrive", DELIVERY),
    ("can i cancel my order", CANCEL), ("cancel my order", CANCEL),
    ("how do i return an item", RETURN), ("i want to return this product", RETURN),
    ("when will i get my refund", REFUND), ("i want my money back", REFUND),
    ("can i change my address", ADDRESS), ("wrong delivery address", ADDRESS),
    ("what payment methods do you accept", PAYMENT), ("can i pay with upi", PAYMENT),
    ("i received a damaged item", AGENT), ("my product is broken", AGENT),
    ("money was taken but no order was placed", AGENT), ("payment deducted but order failed", AGENT),
    ("i want to make a complaint", AGENT), ("i want to talk to a human agent", AGENT),
    ("what is the warranty period", WARRANTY),
    ("is there a guarantee on this product", WARRANTY),
]

# Common words that do not tell us the topic
COMMON = ["a", "an", "the", "is", "am", "are", "i", "my", "me", "you", "your", "do",
          "does", "can", "will", "to", "how", "what", "when", "this", "was", "but", "want"]

# These always go to a person
URGENT = ["damaged", "broken", "complaint", "deducted", "money was taken", "human"]

# Simple chat that does not need an agent
SMALL_TALK = {
    "hi": "Hi! How can I help?",
    "hello": "Hi! How can I help?",
    "thank you": "You're welcome!",
    "thanks": "You're welcome!",
    "yes": "Sure, please tell me your question.",
    "no": "Okay. Type exit if you're done.",
}

vectorizer = TfidfVectorizer(stop_words=COMMON)
question_vectors = vectorizer.fit_transform([q for q, a in faqs])

def reply(message):
    text = message.lower().strip(" .!?")
    if text in SMALL_TALK:
        return SMALL_TALK[text]
    words = text.replace("'", "").split()
    if "dont" in words or "not" in words:    # negation, so let a person handle it
        return AGENT
    if any(word in message.lower() for word in URGENT):
        return AGENT
    scores = cosine_similarity(vectorizer.transform([message]), question_vectors)[0]
    best = scores.argmax()
    if scores[best] < 0.45:          # not sure, so hand over
        return AGENT
    return faqs[best][1]

print("RetailAssist: Hi! How can I help? (type exit to stop)")
while True:
    message = input("You: ").strip()
    if message.lower() == "exit":
        break
    answer = reply(message)
    print("RetailAssist:", answer)
    if answer == AGENT:
        with open("handover_log.txt", "a") as log:
            log.write(message + "\n")
