from pyscript import document, display

clubs = {
    "Marching Band": {
        "Name": "Marching Band",
        "Description": "A performance-based music group...",
        "Meeting time": "Tuesday and Wednesday 03:00–04:30 PM",
        "Location": "Band Room",
        "Club Moderator": "Mr. Emilio Alumno"
    },
    "Glee Club": {
        "Name": "Glee Club",
        "Description": "A vocal ensemble focused on singing...",
        "Meeting time": "Monday 03:00–05:00 PM",
        "Location": "High School Music Room",
        "Club Moderator": "Mr. Denver Martin"
    },
    "Dance Club": {
        "Name": "Dance Club",
        "Description": "A creative group for students who enjoy dancing.",
        "Meeting time": "Tuesday 03:00–05:00 PM",
        "Location": "Teatro Preciosa",
        "Club Moderator": "Alfred Casesa"
    },
    "Math Club": {
        "Name": "Math Club",
        "Description": "A community for students who enjoy problem-solving.",
        "Meeting time": "Monday 02:30–03:30 PM",
        "Location": "Room 404",
        "Club Moderator": "Mr. Nicole Gabuya"
    },
    "Communication Arts Club": {
        "Name": "Communication Arts Club",
        "Description": "A club dedicated to writing and media.",
        "Meeting time": "Wed & Fri 03:00–04:00 PM",
        "Location": "Room 406",
        "Club Moderator": "Ms. Yannis Fernandez"
    },
    "Social Science Club": {
        "Name": "Social Science Club",
        "Description": "A club for students interested in history & culture.",
        "Meeting time": "Tuesday 03:00–04:00 PM",
        "Location": "Room 409",
        "Club Moderator": "Mr. Roberto Lim"
    },
    "none": {
        "Name": "",
        "Description": "",
        "Meeting time": "",
        "Location": "",
        "Club Moderator": ""
    }
}

def show_club_info(e):
    selected = document.getElementById("Club-selection").value
    info = clubs[selected]
    html_output = (
        f"<b>Name:</b> {info['Name']}<br>"
        f"<b>Description:</b> {info['Description']}<br>"
        f"<b>Meeting time:</b> {info['Meeting time']}<br>"
        f"<b>Location:</b> {info['Location']}<br>"
        f"<b>Club Moderator:</b> {info['Club Moderator']}<br>"
    )
    document.getElementById("club_info_summary").innerHTML = html_output

def gwa_calculation(e):
    document.getElementById('student_info').innerHTML = ""
    document.getElementById('grade_summary').innerHTML = ""
    document.getElementById('GWA').innerHTML = ""

    firstname = document.getElementById('1stname').value
    lastname = document.getElementById('lastname').value

    science = float(document.getElementById('science').value)
    math = float(document.getElementById('math').value)
    english = float(document.getElementById('english').value)
    filipino = float(document.getElementById('filipino').value)
    ict = float(document.getElementById('ict').value)
    pe = float(document.getElementById('pe').value)

    summary = (
        f"Science: {science}<br>"
        f"Math: {math}<br>"
        f"English: {english}<br>"
        f"Filipino: {filipino}<br>"
        f"ICT: {ict}<br>"
        f"PE: {pe}"
    )

    gwa = (science + math + english + filipino + ict + pe) / 6

    display(f"Name: {firstname} {lastname}", target='student_info')
    document.getElementById('grade_summary').innerHTML = summary
    display(f"Your General Weighted Average (GWA) is: {gwa:.2f}", target='GWA')