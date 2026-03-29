from django.test import TestCase

# Create your tests here.
import random
from Dashboard.models import TemplateName
# Create your views here.


def generate_rand_word_data():
    value = round(random.uniform(1, 50), 0)
    return value


def generate_rand_r_data():
    r = random.uniform(1, 50)
    return r


def DhashboardData():
    response = {"readResults": []}
    tag_id = TemplateName.objects.last().temp_cards
    tag_id = eval(tag_id)
    for tag in tag_id:
        response['readResults'].append(
            {"id": tag, "s": "true", "r": generate_rand_r_data(),
             "v": generate_rand_word_data(), "t": ""}
        )
    return response
