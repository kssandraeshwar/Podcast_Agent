import argparse
from agents.research_agent import research_topic
from agents.script_agent import generate_script
from agents.tts_agent import generate_audio
from agents.rss_agent import update_rss


def run_pipeline(topic):

    print("Researching...")
    research = research_topic(topic)

    print("Generating Script...")
    script = generate_script(topic, research)

    print("Generating Audio...")
    audio_file = generate_audio(script, topic.replace(" ", "_"))

    print("Updating RSS...")
    update_rss(topic, audio_file)

    print("Episode Created Successfully!")

    # ✅ IMPORTANT: Return values for Streamlit
    return script, audio_file


if __name__ == "__main__":
    topic = input("Enter podcast topic: ")
    script, audio = run_pipeline(topic)