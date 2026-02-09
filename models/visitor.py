from odoo import models, fields
from odoo.exceptions import UserError
import requests
import logging
from datetime import datetime

_logger = logging.getLogger(__name__)


class IpVisitor(models.Model):
    _name = 'ip.visitor'
    _description = 'Seguimiento de visitantes por IP'
    _rec_name = 'ip'

    api_key = fields.Char(string='Clave API', required=True)

    ip = fields.Char(string='Dirección IP', readonly=True)
    country = fields.Char(string='País', readonly=True)
    city = fields.Char(string='Ciudad', readonly=True)
    longitude = fields.Char(string='Longitud', readonly=True)
    latitude = fields.Char(string='Latitud', readonly=True)
    isp = fields.Char(string='Proveedor de servicios', readonly=True)
    organization = fields.Char(string='Organización', readonly=True)
    visit_time = fields.Datetime(string='Hora de la visita', readonly=True)

    def get_visitor_data(self):
        api_url = f"https://api.ipgeolocation.io/ipgeo?apiKey={self.api_key}"

        try:
            response = requests.get(api_url)

            if response.status_code == 200:
                data = response.json()

                self.ip = data.get('ip')
                self.country = data.get('country_name')
                self.city = data.get('city')
                self.longitude = data.get('longitude')
                self.latitude = data.get('latitude')
                self.isp = data.get('isp')
                self.organization = data.get('organization')
                self.visit_time = datetime.now()

            else:
                raise UserError(
                    f"Error al obtener datos de geolocalización. Código: {response.status_code}"
                )

        except requests.exceptions.RequestException as e:
            _logger.error("Error al conectar con ipgeolocation: %s", str(e))
            raise UserError("No se pudo conectar con la API de ipgeolocation.")
