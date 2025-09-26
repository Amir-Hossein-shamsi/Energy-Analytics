# Smart Energy Analytics: A GraphQL API for Smart Devices 💡

This project is a small, but powerful, **Django** and **GraphQL** application designed to store and analyze energy consumption data from smart devices. It uses **MongoDB** as its primary database through the **MongoEngine** library, exposing a flexible and efficient **GraphQL API** with **Graphene**.

-----

## 🚀 Key Features

  * **Django + GraphQL:** A robust backend built with the popular Django framework, enhanced with a modern GraphQL API.
  * **MongoDB Integration:** Stores device energy readings efficiently in a NoSQL database, ideal for time-series data.
  * **Flexible API:** The GraphQL endpoint allows for precise data fetching, letting you query exactly what you need.
  * **CSV Import:** Includes a convenient management command for bulk-importing historical data.
  * **Docker Ready:** Easily spin up a local MongoDB instance using `docker-compose`.

-----

## 🛠️ Getting Started (Local Development)

Follow these simple steps to get the project up and running on your local machine.

### 1\. Prerequisites

Make sure you have **Docker** and **Python 3.12+** installed.

### 2\. Setup

Start the local MongoDB database.

```bash
docker compose up -d
```

Create a Python virtual environment and activate it.

```bash
python -m venv .venv && source .venv/bin/activate
```

Install the project dependencies.

```bash
pip install -r requirements.txt
```

### 3\. Running the App

Run database migrations and start the Django development server.

```bash
python manage.py migrate
python manage.py runserver
```

The application will now be running and accessible at `http://127.0.0.1:8000/`.

-----

## ⚡ Using the GraphQL API

The GraphQL endpoint is available at `POST/GET /graphql/`. You can use a GraphQL client (like GraphiQL or Insomnia) to interact with the API.

### Example Queries and Mutations

#### **Fetch recent readings:**

This query retrieves the 10 most recent energy readings.

```graphql
query {
  recentEnergy(limit: 10) {
    id
    deviceId
    timestamp
    energyKwh
    location
  }
}
```

#### **Fetch readings for a specific device within a time range:**

This query filters readings for a specific `deviceId` over a set period.

```graphql
query {
  energyByDevice(
    deviceId: "device-123",
    limit: 50,
    start: "2025-01-01T00:00:00Z",
    end: "2025-01-31T23:59:59Z"
  ) {
    id
    timestamp
    energyKwh
  }
}
```

#### **Insert a new energy reading (Mutation):**

Use this mutation to add new data to the database.

```graphql
mutation {
  createEnergy(data: {
    deviceId: "device-123",
    energyKwh: 3.14,
    voltage: 230,
    current: 0.013,
    location: "Lab",
    tags: ["solar","inverter"]
  }) {
    ok
    energy {
      id
      deviceId
      energyKwh
      timestamp
    }
  }
}
```

-----

## 📊 CSV Data Import

To import energy data from a CSV file, use the built-in Django management command.

```bash
python manage.py import_csv path/to/your/readings.csv
```

-----

## 🤝 Contributing

Contributions are welcome\! Please ensure you:

  * Add **tests** for any new features or bug fixes.
  * Keep **schema** and **model** changes synchronized.
  * Use the `docker-compose.yml` file to ensure local development environments match the CI/CD pipeline.

-----

## 📖 Project Structure & Quick Links

  * **Django App:** [`manage.py`](https://www.google.com/search?q=manage.py)
  * **Configuration:** [`energy_analysor/settings.py`](https://www.google.com/search?q=energy_analysor/settings.py) (uses `python-decouple` for environment variables)
  * **URLs / GraphQL Endpoint:** [`energy_analysor/urls.py`](https://www.google.com/search?q=energy_analysor/urls.py)
  * **MongoEngine Connection:** [`devices/apps.py`](https://www.google.com/search?q=devices/apps.py)
  * **Models:** [`devices/models.py`](https://www.google.com/search?q=devices/models.py) (defines the `EnergyUsage` document)
  * **GraphQL Schema:** [`devices/schema.py`](https://www.google.com/search?q=devices/schema.py) (includes mutations like `CreateEnergy`)
  * **Dependencies:** [`requirements.txt`](https://www.google.com/search?q=requirements.txt) & [`pyproject.toml`](https://www.google.com/search?q=pyproject.toml)