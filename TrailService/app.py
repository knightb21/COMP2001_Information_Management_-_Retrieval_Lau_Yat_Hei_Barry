from flask import Flask, request, jsonify
from flasgger import Swagger
import pyodbc

app = Flask(__name__)
swagger = Swagger(app)


conn = pyodbc.connect(
    'DRIVER={ODBC Driver 18 for SQL Server};'
    'SERVER=dist-6-505.uopnet.plymouth.ac.uk;'
    'DATABASE=COMP2001_HK_YLau;'
    'UID=HK_YLau;'
    'PWD=16kG8aIg;'
    'Encrypt=no;'
)
cursor = conn.cursor()


@app.route('/trails', methods=['GET'])
def get_trails():
    """
    Get all trails
    ---
    responses:
      200:
        description: A list of trails
        schema:
          type: array
          items:
            type: object
            properties:
              TrailID:
                type: integer
              TrailName:
                type: string
              Summary:
                type: string
    """
    cursor.execute("SELECT TrailID, TrailName, Summary FROM CW2.Trail")
    rows = cursor.fetchall()
    trails = []
    for row in rows:
        trails.append({
            "TrailID": row.TrailID,
            "TrailName": row.TrailName,
            "Summary": row.Summary
        })
    return jsonify(trails)


@app.route('/trails', methods=['POST'])
def add_trail():
    """
    Add a new trail
    ---
    parameters:
      - name: TrailID
        in: formData
        type: integer
        required: true
      - name: TrailName
        in: formData
        type: string
        required: true
      - name: Summary
        in: formData
        type: string
        required: true
    responses:
      200:
        description: Trail added successfully
    """
    trail_id = request.form.get('TrailID')
    trail_name = request.form.get('TrailName')
    summary = request.form.get('Summary')

    cursor.execute(
        "INSERT INTO CW2.Trail (TrailID, TrailName, Summary, UserID, DifficultyCode, RouteTypeCode) VALUES (?, ?, ?, 1, 1, 1)",
        (trail_id, trail_name, summary)
    )
    conn.commit()
    return jsonify({"message": "Trail added successfully"})


@app.route('/trails/<int:trail_id>', methods=['PUT'])
def update_trail(trail_id):
    """
    Update an existing trail
    ---
    parameters:
      - name: trail_id
        in: path
        type: integer
        required: true
      - name: TrailName
        in: formData
        type: string
        required: true
      - name: Summary
        in: formData
        type: string
        required: true
    responses:
      200:
        description: Trail updated successfully
    """
    trail_name = request.form.get('TrailName')
    summary = request.form.get('Summary')

    cursor.execute(
        "UPDATE CW2.Trail SET TrailName = ?, Summary = ? WHERE TrailID = ?",
        (trail_name, summary, trail_id)
    )
    conn.commit()
    return jsonify({"message": "Trail updated successfully"})


@app.route('/trails/<int:trail_id>', methods=['DELETE'])
def delete_trail(trail_id):
    """
    Delete a trail and its related logs
    ---
    parameters:
      - name: trail_id
        in: path
        type: integer
        required: true
    responses:
      200:
        description: Trail and related logs deleted successfully
    """
  
    cursor.execute("DELETE FROM CW2.TrailLog WHERE TrailID = ?", (trail_id,))
   
    cursor.execute("DELETE FROM CW2.Trail WHERE TrailID = ?", (trail_id,))
    conn.commit()
    return jsonify({"message": "Trail and related logs deleted successfully"})


if __name__ == '__main__':
    app.run(debug=True)