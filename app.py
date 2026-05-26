import time
from chat_memory_ttl import add_messages, get_recent_messages   


if __name__ == "__main__":
    user_id = "Mehul"
    
    add_messages(user_id, "Hi")
    add_messages(user_id, "What is your name?")
    add_messages(user_id, "This product is good")


    print("Chat Stored in redis......")
    messages = get_recent_messages(user_id)
    for i in messages:
        print("-", i)
    
    print("\n Waiting for time to delete...!!")
    time.sleep(20)
    
    print("\n After TTL expireed")
    messages = get_recent_messages(user_id)
    print(messages)