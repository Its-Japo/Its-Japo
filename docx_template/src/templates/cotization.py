"""
Cotization (Quote) template for service proposals.
Based on the CotizacionFinalGTQ.pdf structure.
"""

import json
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from base_template import BaseTemplate, ASSETS_DIR, FONT_FAMILY, HEADING_COLOR, TEXT_STRONG, TEXT_BODY

BANK_LOGOS_DIR = os.path.join(ASSETS_DIR, "banks")

# Payment accounts are personal data, so they live outside version control:
# data/payment_accounts.json (git-ignored). Copy
# data/payment_accounts.example.json to that path and fill in the real values.
DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "data")


def load_payment_accounts():
    """Real accounts if configured locally, otherwise the placeholder example."""
    for name in ("payment_accounts.json", "payment_accounts.example.json"):
        path = os.path.join(DATA_DIR, name)
        if os.path.exists(path):
            with open(path, encoding="utf-8") as fh:
                return json.load(fh)
    return {}


DEFAULT_PAYMENT_ACCOUNTS = load_payment_accounts()


class CotizationTemplate(BaseTemplate):
    """
    Cotization (service quote) document template.

    Structure:
    1. Resumen Ejecutivo
    2. Detalle de Módulos
    3. Detalle de Trabajo (table)
    4. Inversión (table)
    5. Garantía y Soporte
    6. Condiciones Comerciales
       - Forma de Pago (+ cuentas bancarias)
       - Tiempo de Entrega
       - Propiedad del Sistema
       - Confidencialidad
       - Aceptación
    """

    def __init__(
        self,
        title="COTIZACIÓN DE SERVICIOS",
        subtitle="",
        executive_summary="",
        modules=None,
        tasks=None,
        investment=None,
        warranty=None,
        conditions=None,
        payment_accounts=None,
        **kwargs
    ):
        """
        Initialize the cotization template.

        Args:
            title: Main document title
            subtitle: Subtitle (e.g., project name)
            executive_summary: Executive summary text (str, blank lines split
                paragraphs) or list of paragraph strings
            modules: List of dicts with 'name' and 'description'
            tasks: List of dicts with 'module', 'task', 'description', 'layer'
            investment: Dict with 'items' (list of dicts) and 'total'
            warranty: Dict with 'period', 'items', 'exclusions'
            conditions: Dict with 'payment', 'payment_note', 'delivery',
                'ownership', 'confidentiality', 'acceptance'
            payment_accounts: Dict with 'holder', 'currency_label', 'intro' and
                'accounts' (list of dicts with 'bank', 'number', 'logo').
                Defaults to DEFAULT_PAYMENT_ACCOUNTS; pass False to omit.
            **kwargs: Arguments passed to BaseTemplate
        """
        super().__init__(**kwargs)
        self.title = title
        self.subtitle = subtitle
        self.executive_summary = executive_summary
        self.modules = modules or []
        self.tasks = tasks or []
        self.investment = investment or {}
        self.warranty = warranty or {}
        self.conditions = conditions or {}

        if payment_accounts is None:
            self.payment_accounts = DEFAULT_PAYMENT_ACCOUNTS
        else:
            self.payment_accounts = payment_accounts or {}

    def _add_title_section(self):
        """Add the main title and subtitle."""
        # Main title
        title_para = self.doc.add_paragraph()
        self._set_paragraph_indent(title_para)
        title_para.alignment = WD_ALIGN_PARAGRAPH.CENTER

        title_run = title_para.add_run(self.title)
        title_run.bold = True
        title_run.font.name = FONT_FAMILY
        title_run.font.size = Pt(24)
        title_run.font.color.rgb = TEXT_STRONG

        # Subtitle
        if self.subtitle:
            subtitle_para = self.doc.add_paragraph()
            self._set_paragraph_indent(subtitle_para)
            subtitle_para.alignment = WD_ALIGN_PARAGRAPH.CENTER

            subtitle_run = subtitle_para.add_run(self.subtitle)
            subtitle_run.italic = True
            subtitle_run.font.name = FONT_FAMILY
            subtitle_run.font.size = Pt(12)
            subtitle_run.font.color.rgb = TEXT_BODY

        self.add_spacer()

    def _add_executive_summary(self):
        """Add the executive summary section."""
        if not self.executive_summary:
            return

        self.add_heading("1. Resumen Ejecutivo", level=1)
        self.add_paragraphs(self.executive_summary)
        self.add_spacer()

    def _add_modules_section(self):
        """Add the modules detail section."""
        if not self.modules:
            return

        self.add_heading("2. Detalle de Módulos", level=1)

        for i, module in enumerate(self.modules, 1):
            # Module heading
            heading_text = f"2.{i} {module.get('name', '')}"
            self.add_heading(heading_text, level=2)

            # Module description
            if module.get('description'):
                self.add_paragraphs(module['description'])

        self.add_spacer()

    def _add_tasks_section(self):
        """Add the tasks detail table section."""
        if not self.tasks:
            return

        self.add_heading("3. Detalle de Trabajo", level=1)

        headers = ["Módulo", "Tarea", "Descripción", "Capa"]
        rows = [
            [
                task.get('module', ''),
                task.get('task', ''),
                task.get('description', ''),
                task.get('layer', '')
            ]
            for task in self.tasks
        ]

        self.add_table(headers, rows)
        self.add_spacer()

    def _add_investment_section(self):
        """Add the investment/pricing section."""
        if not self.investment:
            return

        self.add_heading("4. Inversión", level=1)

        items = self.investment.get('items', [])
        currency = self.investment.get('currency', 'GTQ')

        # The description column only appears when at least one item has one
        with_description = any(item.get('description') for item in items)

        def money(amount):
            return f"{currency} {amount:,.2f}"

        def row(label, description, amount):
            return [label, description, money(amount)] if with_description \
                else [label, money(amount)]

        headers = ["Componente", "Descripción", currency] if with_description \
            else ["Componente", currency]
        rows = [
            row(item.get('component', ''),
                item.get('description', ''),
                item.get('amount', 0))
            for item in items
        ]

        # Add subtotal and total
        subtotal = self.investment.get('subtotal', 0)
        tax_rate = self.investment.get('tax_rate', 0)
        total = self.investment.get('total', 0)

        rows.append(row("SUBTOTAL", "", subtotal))
        if tax_rate:
            rows.append(row(f"TOTAL + IVA({tax_rate}%)", "", total))

        self.add_table(headers, rows)
        self.add_spacer()

    def _add_warranty_section(self):
        """Add the warranty and support section."""
        if not self.warranty:
            return

        self.add_heading("5. Garantía y Soporte", level=1)

        # Warranty period
        if self.warranty.get('period'):
            self.add_heading("Período de Garantía", level=2)
            self.add_paragraph(self.warranty['period'])

        # Warranty items
        if self.warranty.get('items'):
            self.add_bullet_list(self.warranty['items'])

        # Exclusions
        if self.warranty.get('exclusions'):
            self.add_heading("Exclusiones", level=2)
            self.add_bullet_list(self.warranty['exclusions'])

        self.add_spacer()

    def _add_payment_accounts(self):
        """Add the bank accounts block (holder, currency and logo table)."""
        accounts = self.payment_accounts.get('accounts') if self.payment_accounts else None
        if not accounts:
            return

        if self.payment_accounts.get('intro'):
            self.add_paragraphs(self.payment_accounts['intro'])

        if self.payment_accounts.get('holder'):
            holder_para = self.add_paragraph(self.payment_accounts['holder'], bold=True)
            holder_para.paragraph_format.space_after = Pt(0)

        if self.payment_accounts.get('currency_label'):
            currency_para = self.add_paragraph(
                self.payment_accounts['currency_label'], bold=True
            )
            currency_para.paragraph_format.space_before = Pt(0)

        entries = []
        for account in accounts:
            logo = account.get('logo')
            if logo and not os.path.isabs(logo):
                logo = os.path.join(BANK_LOGOS_DIR, logo)

            entries.append({
                'image': logo,
                'image_width': Cm(account.get('logo_width_cm', 3.5)),
                'lines': [
                    account.get('bank', ''),
                    f"Cuenta No: {account['number']}" if account.get('number') else '',
                ],
            })

        self.add_image_caption_table(entries)
        self.add_spacer()

    def _add_conditions_section(self):
        """Add the commercial conditions section."""
        if not self.conditions:
            return

        self.add_heading("6. Condiciones Comerciales", level=1)

        # Payment terms
        if self.conditions.get('payment'):
            self.add_heading(
                self.conditions.get('payment_heading', 'Forma de Pago'), level=2
            )
            if isinstance(self.conditions['payment'], list):
                self.add_bullet_list(self.conditions['payment'])
            else:
                self.add_paragraphs(self.conditions['payment'])

            if self.conditions.get('payment_note'):
                self.add_paragraphs(self.conditions['payment_note'])

            self._add_payment_accounts()

        # Delivery time
        if self.conditions.get('delivery'):
            self.add_heading("Tiempo de Entrega", level=2)
            self.add_paragraphs(self.conditions['delivery'])

        # Ownership
        if self.conditions.get('ownership'):
            self.add_heading("Propiedad del Sistema", level=2)
            self.add_paragraphs(self.conditions['ownership'])

        # Confidentiality
        if self.conditions.get('confidentiality'):
            self.add_heading("Confidencialidad", level=2)
            self.add_paragraphs(self.conditions['confidentiality'])

        # Acceptance
        if self.conditions.get('acceptance'):
            self.add_heading("Aceptación", level=2)
            self.add_paragraphs(self.conditions['acceptance'])

    def build(self):
        """Build the complete cotization document."""
        super().build()

        self._add_title_section()
        self._add_executive_summary()
        self._add_modules_section()
        self._add_tasks_section()
        self._add_investment_section()
        self._add_warranty_section()
        self._add_conditions_section()


def create_cotization_template(output_path="cotization_template.docx", **kwargs):
    """
    Create a cotization template document.

    Args:
        output_path: Path to save the document
        **kwargs: Arguments passed to CotizationTemplate

    Returns:
        Path to the created document
    """
    template = CotizationTemplate(**kwargs)
    template.build()
    template.save(output_path)
    return output_path


# Example usage with sample data
SAMPLE_DATA = {
    "title": "COTIZACIÓN DE SERVICIOS",
    "subtitle": "Desarrollo de Sistema - NombreProyecto",
    "executive_summary": """Sistema integral diseñado para centralizar y automatizar las operaciones del negocio. La plataforma abarca la administración completa de los procesos requeridos.

El sistema está compuesto por módulos funcionales que cubren desde el sitio público informativo hasta un portal administrativo completo.""",

    "modules": [
        {
            "name": "Sitio Público Informativo",
            "description": "Página web de acceso público donde los clientes potenciales podrán conocer los servicios ofrecidos, información de contacto y datos relevantes de la empresa."
        },
        {
            "name": "Acceso y Seguridad",
            "description": "Sistema de inicio de sesión seguro con control de accesos personalizado. Cada usuario verá únicamente las secciones y funciones que correspondan a su rol."
        },
        {
            "name": "Administración de Usuarios",
            "description": "Panel de control para gestionar el equipo de trabajo: crear nuevas cuentas, asignar roles y permisos, habilitar o deshabilitar accesos."
        },
    ],

    "tasks": [
        {"module": "Externo", "task": "Desarrollo de landing page", "description": "Landing page informativa con SEO", "layer": "Webapp"},
        {"module": "Auth", "task": "Desarrollo de página de login", "description": "Página de inicio de sesión", "layer": "Webapp"},
        {"module": "Auth", "task": "Desarrollo de servicio de auth", "description": "Servicio de autenticación con manejo de sesiones", "layer": "Api"},
        {"module": "Usuarios", "task": "Panel de administración", "description": "Panel para gestionar usuarios y roles", "layer": "Webapp"},
    ],

    "investment": {
        "currency": "GTQ",
        "items": [
            {"component": "Aplicación Web (Webapp)", "description": "Interfaces y formularios", "amount": 17500},
            {"component": "Servicios (Api)", "description": "Lógica e integraciones", "amount": 22500},
            {"component": "Infraestructura (Infra)", "description": "BD, pruebas y CI/CD", "amount": 10000},
        ],
        "subtotal": 50000,
        "tax_rate": 5,
        "total": 52500
    },

    "warranty": {
        "period": "El sistema cuenta con una garantía de 90 días a partir de la entrega final:",
        "items": [
            "Corrección de errores en las funcionalidades entregadas",
            "Ajustes menores que no impliquen nuevas funcionalidades",
            "Soporte para resolución de incidencias",
            "Asistencia en la configuración inicial"
        ],
        "exclusions": [
            "Nuevas funcionalidades no contempladas en esta propuesta",
            "Problemas por modificaciones realizadas por terceros",
            "Fallas en servicios externos",
            "Capacitación adicional"
        ]
    },

    "conditions": {
        "payment_heading": "Forma de Pago (Sujeto a cada fase)",
        "payment": [
            "50% al inicio del proyecto",
            "50% al finalizar el proyecto"
        ],
        "payment_note": "Se otorgará un plazo de crédito de hasta 60 días calendario para la cancelación del saldo pendiente correspondiente al último pago.",
        "delivery": [
            "Se implementa una metodología de entrega por fases.",
            "La fecha de entrega está condicionada a que el cliente proporcione oportunamente la información solicitada, retroalimentación, aprobaciones y materiales requeridos durante cada etapa del proyecto.",
            "Cualquier retraso en aprobaciones, revisiones, entrega de contenido o toma de decisiones podrá modificar el cronograma inicialmente planteado."
        ],
        "ownership": [
            "La titularidad del código fuente y de los entregables desarrollados permanecerá bajo propiedad del desarrollador hasta que se haya completado la totalidad del pago acordado.",
            "Mientras existan saldos pendientes, el cliente cuenta únicamente con una licencia de uso temporal, no exclusiva e intransferible sobre las funcionalidades entregadas, limitada a la operación de su negocio y sin derecho a modificarlas, redistribuirlas o comercializarlas.",
            "Una vez completado el pago total, la propiedad del código desarrollado se transfiere de forma íntegra y definitiva al cliente, junto con los derechos de uso, modificación y explotación sobre el mismo."
        ],
        "confidentiality": [
            "Toda la información, documentos, estrategias, prototipos, archivos y materiales compartidos durante el desarrollo del proyecto serán tratados de manera confidencial y utilizados exclusivamente para fines relacionados con la ejecución de los servicios contratados.",
            "Del mismo modo, el cliente se compromete a no compartir, reproducir o distribuir documentos internos, metodologías, procesos, propuestas económicas o materiales de trabajo desarrollados por el desarrollador/ejecutor/proveedor sin autorización."
        ],
        "acceptance": [
            "La aceptación de la presente propuesta podrá realizarse mediante confirmación escrita por correo electrónico a joaquin.puenteg@outlook.com, o mensaje por el canal de comunicación de primer contacto.",
            "Una vez aprobada la propuesta, ambas partes deberán formalizar la relación profesional mediante la firma del contrato de prestación de servicios correspondiente, el cual establecerá de manera detallada los alcances, responsabilidades, condiciones de pago y demás aspectos relacionados con la ejecución del proyecto.",
            "El cliente se compromete a proporcionar la información necesaria y completar la documentación requerida para la formalización del proyecto en el menor tiempo posible, con el fin de evitar retrasos en las fechas estimadas de inicio y entrega.",
            "El inicio efectivo de cualquier fase de trabajo estará condicionado tanto a la firma del contrato como a la recepción del anticipo correspondiente."
        ]
    }
}


if __name__ == "__main__":
    # Generate with sample data
    create_cotization_template("cotization_sample.docx", **SAMPLE_DATA)
