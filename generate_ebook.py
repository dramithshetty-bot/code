import textwrap

CONTENT = {
    "title": "The Impact of Bad Posture on Your Health",
    "chapters": [
        {
            "heading": "Introduction",
            "text": (
                "Posture is the position in which you hold your body while standing, sitting, or lying down. "
                "Many people develop the habit of slouching or hunching, especially when using computers or "
                "mobile devices. This eBook explores how such habits can affect overall health."
            ),
        },
        {
            "heading": "Musculoskeletal Strain",
            "text": (
                "Poor posture places extra stress on muscles and ligaments. Over time, this can lead to "
                "chronic pain, reduced flexibility, and injuries in areas such as the neck, shoulders, and back."
            ),
        },
        {
            "heading": "Reduced Lung Function",
            "text": (
                "Slouching compresses the lungs, limiting their ability to expand fully. This reduction in "
                "lung capacity can decrease oxygen intake and lead to fatigue or shortness of breath."
            ),
        },
        {
            "heading": "Digestive Issues",
            "text": (
                "An unhealthy posture can compress abdominal organs, slowing digestion and contributing "
                "to issues such as acid reflux or constipation."
            ),
        },
        {
            "heading": "Mood and Energy Levels",
            "text": (
                "Research suggests that posture influences mental well-being. Sitting or standing upright "
                "can boost mood and energy, while slouching may promote feelings of sadness or stress."
            ),
        },
        {
            "heading": "Preventive Tips",
            "text": (
                "Take frequent breaks, stretch regularly, and arrange workstations ergonomically. "
                "Strengthening core muscles and staying mindful of posture can prevent many of the "
                "negative health effects discussed in this eBook."
            ),
        },
        {
            "heading": "Conclusion",
            "text": (
                "Maintaining good posture is a simple yet powerful way to support long-term health. "
                "Awareness and small daily adjustments can lead to significant improvements in well-being."
            ),
        },
    ],
}


def write_ebook(filename: str = "bad_posture_ebook.txt") -> None:
    """Write the eBook content to a text file.

    Parameters
    ----------
    filename: str
        The path of the file to write.
    """
    with open(filename, "w", encoding="utf-8") as f:
        f.write(CONTENT["title"] + "\n\n")
        for chapter in CONTENT["chapters"]:
            f.write(chapter["heading"] + "\n")
            f.write("-" * len(chapter["heading"]) + "\n")
            wrapped = textwrap.fill(chapter["text"], width=80)
            f.write(wrapped + "\n\n")


if __name__ == "__main__":
    write_ebook()
    print("eBook written to 'bad_posture_ebook.txt'")
