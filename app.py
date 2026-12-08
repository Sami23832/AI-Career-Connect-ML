
from flask import Flask, jsonify, request
from recommendation_model import recommend_jobs

app = Flask(__name__)


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "AI Career Connect Machine Learning API is running!",
        "status": "success"
    })


@app.route("/recommend", methods=["POST"])
def recommend():
    try:
        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({
                "status": "error",
                "message": "Valid JSON data is required."
            }), 400

        student_profile = data.get("student_profile", "")
        jobs = data.get("jobs", [])
        top_n = data.get("top_n", 5)

        if not isinstance(student_profile, str) or not student_profile.strip():
            return jsonify({
                "status": "error",
                "message": "Student profile is required."
            }), 400

        if not isinstance(jobs, list):
            return jsonify({
                "status": "error",
                "message": "Jobs must be a list."
            }), 400

        if not isinstance(top_n, int) or isinstance(top_n, bool) or not 1 <= top_n <= 50:
            return jsonify({
                "status": "error",
                "message": "top_n must be an integer between 1 and 50."
            }), 400

        for job in jobs:
            if not isinstance(job, dict):
                return jsonify({
                    "status": "error",
                    "message": "Each job must be an object."
                }), 400

        results = recommend_jobs(
            student_profile,
            jobs,
            top_n=top_n
        )

        return jsonify({
            "status": "success",
            "count": len(results),
            "recommendations": results
        })

    except ValueError as error:
        return jsonify({
            "status": "error",
            "message": "Could not compare the supplied job descriptions."
        }), 400

    except Exception:
        app.logger.exception("Recommendation request failed")
        return jsonify({
            "status": "error",
            "message": "An internal error occurred."
        }), 500


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )
