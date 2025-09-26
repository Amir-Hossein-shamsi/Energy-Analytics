import graphene
from graphene import Field, List, Int, Float, String, DateTime, Boolean
from graphene_mongo import MongoengineObjectType
from .models import EnergyUsage

# Graphene/Mongo type
class EnergyUsageType(MongoengineObjectType):
    """A document representing a single energy usage reading from a device."""
    class Meta:
        model = EnergyUsage

# Query root
class Query(graphene.ObjectType):
    """GraphQL queries for energy usage data."""
    energy_by_device = List(EnergyUsageType, device_id=String(required=True), limit=Int(), start=DateTime(), end=DateTime())
    recent_energy = List(EnergyUsageType, limit=Int())

    def resolve_energy_by_device(self, info, device_id, limit=100, start=None, end=None):
        """Fetch energy readings for a specific device, with optional time range and limit."""
        q = EnergyUsage.objects(device_id=device_id)
        if start:
            q = q.filter(timestamp__gte=start)
        if end:
            q = q.filter(timestamp__lte=end)
        return list(q.order_by("-timestamp")[:limit])

    def resolve_recent_energy(self, info, limit=50):
        """Fetch the most recent energy readings across all devices."""
        return list(EnergyUsage.objects.order_by("-timestamp")[:limit])

# Mutation to insert new reading
class CreateEnergyInput(graphene.InputObjectType):
    """Input data for creating a new energy reading."""
    device_id = String(required=True)
    energy_kwh = Float(required=True)
    voltage = Float()
    current = Float()
    location = String()
    device_type = String()
    tags = List(String)

class CreateEnergy(graphene.Mutation):
    """Mutation to create a new energy usage reading."""
    class Arguments:
        data = CreateEnergyInput(required=True)

    ok = Boolean()
    energy = Field(EnergyUsageType)

    @classmethod
    def mutate(cls, root, info, data):
        """Saves a new energy reading to the database."""
        data_dict = {k: v for k, v in data.items()}  # convert input to dict
        energy_reading = EnergyUsage(**data_dict)
        energy_reading.save()
        return CreateEnergy(ok=True, energy=energy_reading)

class Mutation(graphene.ObjectType):
    """Root mutation for the schema."""
    create_energy = CreateEnergy.Field()

schema = graphene.Schema(query=Query, mutation=Mutation)
