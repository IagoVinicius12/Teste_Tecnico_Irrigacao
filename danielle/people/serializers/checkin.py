from people.models import Checkin
from rest_framework import serializers

from people.models import PatientCompanionCheckin


class CheckinSerializer(serializers.ModelSerializer):
    def validate(self, data):
        # check if patient have a companion
        if data['reason'] == 'patient':
            if 'companion' not in data.keys():
                raise serializers.ValidationError(
                    {'companion': 'Todo paciente deve ter acompanhante.'})
            else:
                if not data['companion']:
                    raise serializers.ValidationError(
                        {'companion': 'Campo acompanhante não pode ser nulo.'})
        return data

    class Meta:
        model = Checkin
        exclude = ['updated_at', 'created_at']


class PatientCompanionCheckinSerializer(serializers.ModelSerializer):
    class Meta:
        model = PatientCompanionCheckin
        exclude = ['updated_at', 'created_at']