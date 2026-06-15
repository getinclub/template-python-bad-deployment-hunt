from solver import find_bad_deployment
from incident import get_api_call_count, get_actual_bad_commit

if __name__ == "__main__":
    print("🔍 Starting deployment hunt...\n")

    result = find_bad_deployment(500)
    calls_made = get_api_call_count()
    actual_bad = get_actual_bad_commit()

    print("-" * 40)
    if result == actual_bad:
        print(f"✅ SUCCESS! Bad commit found: #{result}")
        print(f"🔥 WOW FACTOR: You found it in {calls_made} API calls!")
        print(f"🐢 Linear search would have taken: {actual_bad} API calls.")
        print(f"⚡ You saved {actual_bad - calls_made} unnecessary CI/CD checks!")
    else:
        print(f"❌ FAILED. You returned #{result}, but the bad commit was #{actual_bad}.")
        print(f"API Calls made: {calls_made} (Limit is 20)")
