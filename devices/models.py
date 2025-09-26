import mongoengine as me

class EnergyUsage(me.Document):
    meta = {"collection": "energy_usage", "ordering": ["-timestamp"]}
    device_id = me.StringField(required=True)
    timestamp = me.DateTimeField(default=me.fields.datetime.datetime.utcnow)
    energy_kwh = me.FloatField(required=True)
    voltage = me.FloatField()
    current = me.FloatField()
    location = me.StringField()
    device_type = me.StringField()
    tags = me.ListField(me.StringField())

    def to_dict(self):
        return {
            "id": str(self.id),
            "device_id": self.device_id,
            "timestamp": self.timestamp.isoformat(),
            "energy_kwh": self.energy_kwh,
            "location": self.location,
        }
