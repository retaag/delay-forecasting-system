from flask import Blueprint, render_template, request, redirect, url_for, session
from db import mysql

prediction_bp = Blueprint("prediction", __name__)


@prediction_bp.route("/prediction/flight", methods=["GET", "POST"])
def flight_prediction():
    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    if session.get("role") != "user":
        return redirect(url_for("auth.login"))

    if request.method == "POST":
        airport_name = request.form["airport_name"].strip()
        airline_name = request.form["airline_name"].strip()
        weather_condition = request.form["weather_condition"]
        airport_traffic = request.form["airport_traffic"]
        aircraft_status = request.form["aircraft_status"]
        flight_time = request.form["flight_time"]
        travel_season = request.form["travel_season"]

        score = 0

        weather_scores = {
            "Clear": 0,
            "Cloudy": 10,
            "Rainy": 20,
            "Stormy": 30,
            "Foggy": 25
        }
        score += weather_scores.get(weather_condition, 0)

        traffic_scores = {
            "Low": 5,
            "Medium": 15,
            "High": 25
        }
        score += traffic_scores.get(airport_traffic, 0)

        aircraft_scores = {
            "Ready": 0,
            "Minor Issue": 15,
            "Technical Issue": 30
        }
        score += aircraft_scores.get(aircraft_status, 0)

        flight_time_scores = {
            "Morning": 5,
            "Afternoon": 10,
            "Evening": 15,
            "Night": 10
        }
        score += flight_time_scores.get(flight_time, 0)

        season_scores = {
            "Normal": 5,
            "Holiday": 15,
            "Peak": 20
        }
        score += season_scores.get(travel_season, 0)

        if score < 30:
            delay_status = "No Delay"
            estimated_delay_minutes = 0
            probability_percentage = 20.00
            risk_level = "Low"
            recommendation = "Flight conditions appear stable. Arrive at the airport as scheduled and continue monitoring airline updates."
        elif 30 <= score <= 60:
            delay_status = "Medium Delay"
            estimated_delay_minutes = 30
            probability_percentage = 60.00
            risk_level = "Medium"
            recommendation = "A moderate delay is possible. It is recommended to arrive early and check the latest flight notifications."
        else:
            delay_status = "High Delay"
            estimated_delay_minutes = 60
            probability_percentage = 85.00
            risk_level = "High"
            recommendation = "There is a high chance of delay. You should monitor updates continuously and adjust your travel plan if necessary."

        user_id = session["user_id"]
        cur = mysql.connection.cursor()

        cur.execute("""
            INSERT INTO predictions (
                user_id, domain, delay_status, estimated_delay_minutes,
                probability_percentage, risk_level, total_score, recommendation
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """, (
            user_id,
            "flight",
            delay_status,
            estimated_delay_minutes,
            probability_percentage,
            risk_level,
            score,
            recommendation
        ))

        mysql.connection.commit()
        prediction_id = cur.lastrowid

        cur.execute("""
            INSERT INTO flight_data (
                prediction_id, airport_name, airline_name, weather_condition,
                airport_traffic, aircraft_status, flight_time, travel_season
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """, (
            prediction_id,
            airport_name,
            airline_name,
            weather_condition,
            airport_traffic,
            aircraft_status,
            flight_time,
            travel_season
        ))

        mysql.connection.commit()
        cur.close()

        return redirect(url_for("prediction.flight_result", prediction_id=prediction_id))

    return render_template("flight.html")


@prediction_bp.route("/prediction/flight/result/<int:prediction_id>")
def flight_result(prediction_id):
    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    if session.get("role") != "user":
        return redirect(url_for("auth.login"))

    user_id = session["user_id"]
    cur = mysql.connection.cursor()

    cur.execute("""
        SELECT
            p.id,
            p.domain,
            p.delay_status,
            p.estimated_delay_minutes,
            p.probability_percentage,
            p.risk_level,
            p.total_score,
            p.recommendation,
            p.created_at,
            f.airport_name,
            f.airline_name,
            f.weather_condition,
            f.airport_traffic,
            f.aircraft_status,
            f.flight_time,
            f.travel_season
        FROM predictions p
        INNER JOIN flight_data f ON p.id = f.prediction_id
        WHERE p.id = %s AND p.user_id = %s
    """, (prediction_id, user_id))

    result = cur.fetchone()
    cur.close()

    if not result:
        return redirect(url_for("user.user_dashboard"))

    return render_template("result.html", result=result)


@prediction_bp.route("/prediction/transport", methods=["GET", "POST"])
def transport_prediction():
    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    if session.get("role") != "user":
        return redirect(url_for("auth.login"))

    if request.method == "POST":
        transport_type = request.form["transport_type"]
        route_name = request.form["route_name"].strip()
        distance_km = int(request.form["distance_km"])
        traffic_level = request.form["traffic_level"]
        weather_condition = request.form["weather_condition"]
        vehicle_status = request.form["vehicle_status"]
        rush_hour = request.form["rush_hour"]
        road_condition = request.form["road_condition"]

        score = 0

        if distance_km < 5:
            score += 5
        elif distance_km < 15:
            score += 10
        elif distance_km < 30:
            score += 15
        elif distance_km < 60:
            score += 20
        else:
            score += 25

        traffic_scores = {
            "Low": 5,
            "Medium": 15,
            "High": 30
        }
        score += traffic_scores.get(traffic_level, 0)

        weather_scores = {
            "Clear": 0,
            "Cloudy": 5,
            "Rainy": 15,
            "Stormy": 25,
            "Foggy": 20
        }
        score += weather_scores.get(weather_condition, 0)

        vehicle_scores = {
            "Good": 0,
            "Needs Maintenance": 15,
            "Poor": 25
        }
        score += vehicle_scores.get(vehicle_status, 0)

        rush_scores = {
            "No": 0,
            "Yes": 20
        }
        score += rush_scores.get(rush_hour, 0)

        road_scores = {
            "Good": 0,
            "Moderate": 10,
            "Bad": 20
        }
        score += road_scores.get(road_condition, 0)

        if score < 30:
            delay_status = "No Delay"
            estimated_delay_minutes = 0
            probability_percentage = 25.00
            risk_level = "Low"
            recommendation = "Transport conditions appear stable. You can proceed according to your normal schedule."
        elif 30 <= score <= 60:
            delay_status = "Medium Delay"
            estimated_delay_minutes = 20
            probability_percentage = 60.00
            risk_level = "Medium"
            recommendation = "A moderate transport delay is possible. Consider leaving earlier than usual."
        else:
            delay_status = "High Delay"
            estimated_delay_minutes = 45
            probability_percentage = 85.00
            risk_level = "High"
            recommendation = "There is a high chance of transport delay. It is strongly recommended to plan an alternative route or leave much earlier."

        user_id = session["user_id"]
        cur = mysql.connection.cursor()

        cur.execute("""
            INSERT INTO predictions (
                user_id, domain, delay_status, estimated_delay_minutes,
                probability_percentage, risk_level, total_score, recommendation
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """, (
            user_id,
            "transport",
            delay_status,
            estimated_delay_minutes,
            probability_percentage,
            risk_level,
            score,
            recommendation
        ))

        mysql.connection.commit()
        prediction_id = cur.lastrowid

        cur.execute("""
            INSERT INTO transport_data (
                prediction_id, transport_type, route_name, distance_km, traffic_level,
                weather_condition, vehicle_status, rush_hour, road_condition
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """, (
            prediction_id,
            transport_type,
            route_name,
            distance_km,
            traffic_level,
            weather_condition,
            vehicle_status,
            rush_hour,
            road_condition
        ))

        mysql.connection.commit()
        cur.close()

        return redirect(url_for("prediction.transport_result", prediction_id=prediction_id))

    return render_template("transport.html")


@prediction_bp.route("/prediction/transport/result/<int:prediction_id>")
def transport_result(prediction_id):
    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    if session.get("role") != "user":
        return redirect(url_for("auth.login"))

    user_id = session["user_id"]
    cur = mysql.connection.cursor()

    cur.execute("""
        SELECT
            p.id,
            p.domain,
            p.delay_status,
            p.estimated_delay_minutes,
            p.probability_percentage,
            p.risk_level,
            p.total_score,
            p.recommendation,
            p.created_at,
            t.transport_type,
            t.route_name,
            t.distance_km,
            t.traffic_level,
            t.weather_condition,
            t.vehicle_status,
            t.rush_hour,
            t.road_condition
        FROM predictions p
        INNER JOIN transport_data t ON p.id = t.prediction_id
        WHERE p.id = %s AND p.user_id = %s
    """, (prediction_id, user_id))

    result = cur.fetchone()
    cur.close()

    if not result:
        return redirect(url_for("user.user_dashboard"))

    return render_template("result_transport.html", result=result)


@prediction_bp.route("/prediction/hospital", methods=["GET", "POST"])
def hospital_prediction():
    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    if session.get("role") != "user":
        return redirect(url_for("auth.login"))

    if request.method == "POST":
        hospital_name = request.form["hospital_name"].strip()
        department_name = request.form["department_name"]
        patients_count = int(request.form["patients_count"])
        doctors_count = int(request.form["doctors_count"])
        emergency_cases = int(request.form["emergency_cases"])
        consultation_time = int(request.form["consultation_time"])
        appointment_time = request.form["appointment_time"]
        day_type = request.form["day_type"]

        score = 0

        # Patients count score
        if patients_count < 10:
            score += 5
        elif patients_count < 30:
            score += 10
        elif patients_count < 50:
            score += 20
        else:
            score += 30

        # Doctors count score (reduces delay)
        if doctors_count >= 10:
            score -= 10
        elif doctors_count >= 5:
            score -= 5
        else:
            score += 10

        # Emergency cases score
        if emergency_cases == 0:
            score += 0
        elif emergency_cases <= 3:
            score += 10
        elif emergency_cases <= 6:
            score += 20
        else:
            score += 30

        # Consultation time score
        if consultation_time <= 10:
            score += 5
        elif consultation_time <= 20:
            score += 10
        elif consultation_time <= 30:
            score += 15
        else:
            score += 20

        # Appointment time score
        appointment_scores = {
            "Morning": 5,
            "Afternoon": 10,
            "Evening": 15
        }
        score += appointment_scores.get(appointment_time, 0)

        # Day type score
        day_scores = {
            "Weekday": 10,
            "Weekend": 5,
            "Holiday": 15
        }
        score += day_scores.get(day_type, 0)

        if score < 30:
            delay_status = "No Delay"
            estimated_delay_minutes = 0
            probability_percentage = 20.00
            risk_level = "Low"
            recommendation = "The appointment conditions appear stable. You are likely to be seen on time."
        elif 30 <= score <= 60:
            delay_status = "Medium Delay"
            estimated_delay_minutes = 20
            probability_percentage = 60.00
            risk_level = "Medium"
            recommendation = "A moderate delay is possible. It is recommended to arrive a little early and prepare for a short waiting time."
        else:
            delay_status = "High Delay"
            estimated_delay_minutes = 45
            probability_percentage = 85.00
            risk_level = "High"
            recommendation = "There is a high chance of appointment delay. You should expect extra waiting time and adjust your schedule accordingly."

        user_id = session["user_id"]
        cur = mysql.connection.cursor()

        cur.execute("""
            INSERT INTO predictions (
                user_id, domain, delay_status, estimated_delay_minutes,
                probability_percentage, risk_level, total_score, recommendation
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """, (
            user_id,
            "hospital",
            delay_status,
            estimated_delay_minutes,
            probability_percentage,
            risk_level,
            score,
            recommendation
        ))

        mysql.connection.commit()
        prediction_id = cur.lastrowid

        cur.execute("""
            INSERT INTO hospital_data (
                prediction_id, hospital_name, department_name, patients_count,
                doctors_count, emergency_cases, consultation_time,
                appointment_time, day_type
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """, (
            prediction_id,
            hospital_name,
            department_name,
            patients_count,
            doctors_count,
            emergency_cases,
            consultation_time,
            appointment_time,
            day_type
        ))

        mysql.connection.commit()
        cur.close()

        return redirect(url_for("prediction.hospital_result", prediction_id=prediction_id))

    return render_template("hospital.html")


@prediction_bp.route("/prediction/hospital/result/<int:prediction_id>")
def hospital_result(prediction_id):
    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    if session.get("role") != "user":
        return redirect(url_for("auth.login"))

    user_id = session["user_id"]
    cur = mysql.connection.cursor()

    cur.execute("""
        SELECT
            p.id,
            p.domain,
            p.delay_status,
            p.estimated_delay_minutes,
            p.probability_percentage,
            p.risk_level,
            p.total_score,
            p.recommendation,
            p.created_at,
            h.hospital_name,
            h.department_name,
            h.patients_count,
            h.doctors_count,
            h.emergency_cases,
            h.consultation_time,
            h.appointment_time,
            h.day_type
        FROM predictions p
        INNER JOIN hospital_data h ON p.id = h.prediction_id
        WHERE p.id = %s AND p.user_id = %s
    """, (prediction_id, user_id))

    result = cur.fetchone()
    cur.close()

    if not result:
        return redirect(url_for("user.user_dashboard"))

    return render_template("result_hospital.html", result=result)