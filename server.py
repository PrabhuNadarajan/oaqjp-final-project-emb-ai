"""
Flask application for detecting emotions from user-provided text.

This application uses the EmotionDetection package to analyze
text and identify the dominant emotion.
"""

from flask import Flask, render_template, request
from EmotionDetection.emotion_detection import emotion_detector


app = Flask("Emotion Detection")


@app.route("/emotionDetector")
def emotion_analyzer():
    """
    Analyze the input text and return emotion scores.

    Returns an error message when the dominant emotion is None.
    """

    # Retrieve the text to analyze from the request
    text_to_analyze = request.args.get('textToAnalyze')

    # Call the emotion detector function
    response = emotion_detector(text_to_analyze)

    # Extract the dominant emotion
    dominant_emotion = response['dominant_emotion']

    # Error handling for invalid or blank text
    if dominant_emotion is None:
        return "Invalid text! Please try again!."

    # Extract the emotion scores
    anger = response['anger']
    disgust = response['disgust']
    fear = response['fear']
    joy = response['joy']
    sadness = response['sadness']

    # Return the formatted response
    return (
        f"For the given statement, the system response is "
        f"'anger': {anger}, "
        f"'disgust': {disgust}, "
        f"'fear': {fear}, "
        f"'joy': {joy} and "
        f"'sadness': {sadness}. "
        f"The dominant emotion is {dominant_emotion}."
    )


@app.route("/")
def render_index_page():
    """
    Render the application's home page.
    """
    return render_template('index.html')


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)