"""Catálogo único de categorías y mapas de la colección.

Lo usan tools/gen_docs.py, tools/build_index.py y tools/readme_tables.py.
Cada mapa es <slug>.json + <slug>.html + <slug>.png en la raíz del proyecto,
salvo EC2 Spot, cuyo JSON vive en los examples del skill.
"""

import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
REPO = "aws-mapas-mentales"
SPOT_SLUG = "ec2-spot-instances"
SPOT_JSON = (
    pathlib.Path.home() / ".claude" / "skills" / "infografia-mapa-mental"
    / "examples" / "ec2-spot-instances.json"
)

# (id, nombre de la categoría, nombre corto, slugs en el orden del índice)
CATS = [
    ("computo", "Cómputo", "Cómputo", [
        "amazon-ec2", "ec2-spot-instances", "ec2-on-demand-instances", "compute-savings-plans",
        "ec2-instance-savings-plans", "ec2-reserved-instances", "ec2-dedicated-hosts",
        "aws-lambda", "aws-fargate", "aws-batch", "aws-elastic-beanstalk", "amazon-lightsail",
        "amazon-ecs", "amazon-eks", "amazon-ecr", "aws-outposts-local-zones-wavelength",
    ]),
    ("redes", "Redes y entrega de contenido", "Redes", [
        "aws-transit-gateway", "amazon-route-53", "aws-privatelink", "aws-global-accelerator",
        "amazon-cloudfront", "aws-direct-connect", "aws-site-to-site-vpn", "aws-vpn-cloudhub",
        "amazon-vpc", "application-load-balancer", "network-load-balancer",
        "gateway-load-balancer", "classic-load-balancer", "amazon-api-gateway", "aws-client-vpn",
    ]),
    ("almacenamiento", "Almacenamiento", "Almacenamiento", [
        "amazon-s3", "amazon-s3-standard-ia", "amazon-s3-glacier-instant-retrieval",
        "amazon-s3-glacier-flexible-retrieval", "amazon-s3-glacier-deep-archive",
        "amazon-s3-intelligent-tiering", "amazon-ebs", "amazon-efs", "ec2-instance-store",
        "aws-backup", "amazon-fsx", "aws-elastic-disaster-recovery",
    ]),
    ("bases-datos", "Bases de datos y análisis", "Bases de datos", [
        "amazon-rds", "amazon-aurora", "amazon-dynamodb", "amazon-redshift",
        "amazon-elasticache", "amazon-memorydb-for-redis", "amazon-neptune", "amazon-qldb",
        "amazon-timestream", "amazon-documentdb", "amazon-opensearch-service",
        "amazon-athena", "aws-glue", "amazon-emr", "amazon-quicksight", "aws-data-exchange",
    ]),
    ("integracion", "Integración y mensajería", "Integración", [
        "amazon-sqs", "amazon-sns", "amazon-eventbridge", "amazon-kinesis-data-streams",
        "amazon-msk", "aws-step-functions",
    ]),
    ("migracion", "Migración y transferencia de datos", "Migración", [
        "aws-database-migration-service", "aws-application-migration-service",
        "aws-datasync", "aws-storage-gateway", "aws-transfer-family",
        "aws-migration-hub", "aws-application-discovery-service",
        "aws-schema-conversion-tool", "aws-snow-family", "aws-migration-evaluator",
    ]),
    ("seguridad", "Seguridad, identidad y cumplimiento", "Seguridad", [
        "aws-iam", "aws-waf-vs-shield", "aws-shield-advanced", "amazon-guardduty",
        "amazon-inspector", "aws-security-hub", "iam-permission-sets",
        "service-control-policies", "aws-iam-identity-center", "amazon-cognito",
        "aws-kms", "aws-secrets-manager", "aws-certificate-manager", "aws-audit-manager",
        "amazon-macie", "amazon-detective", "aws-network-firewall", "aws-firewall-manager",
        "aws-artifact", "aws-cloudhsm", "aws-directory-service", "aws-ram",
    ]),
    ("administracion", "Administración y gobernanza", "Administración", [
        "aws-organizations", "aws-control-tower", "aws-service-catalog", "aws-systems-manager",
        "aws-config", "aws-config-rules", "amazon-cloudwatch", "aws-trusted-advisor",
        "aws-cloudtrail", "aws-cloudformation", "aws-auto-scaling", "aws-compute-optimizer",
        "aws-health-dashboard", "aws-launch-wizard", "aws-license-manager",
        "aws-resource-groups-tag-editor", "aws-well-architected-tool", "aws-service-quotas",
    ]),
    ("finanzas", "Facturación, precios y soporte", "Facturación", [
        "aws-budgets", "aws-cost-explorer", "aws-cost-and-usage-report",
        "aws-billing-conductor", "aws-pricing-calculator", "aws-marketplace",
        "aws-support-plans",
    ]),
    ("herramientas", "Herramientas de desarrollador", "Desarrollo", [
        "acceso-a-aws", "aws-cloud9", "aws-appconfig", "aws-codecommit", "aws-codebuild",
        "aws-codedeploy", "aws-codepipeline", "aws-codeartifact", "aws-codestar",
        "aws-x-ray", "aws-amplify", "aws-appsync", "aws-device-farm",
    ]),
    ("ia", "Inteligencia artificial y machine learning", "IA", [
        "amazon-sagemaker", "amazon-comprehend", "amazon-kendra", "amazon-lex",
        "amazon-polly", "amazon-rekognition", "amazon-textract", "amazon-transcribe",
        "amazon-translate", "amazon-q", "aws-quick",
    ]),
    ("iot", "Internet de las cosas (IoT)", "IoT", [
        "aws-iot-core", "aws-iot-greengrass",
    ]),
    ("negocio", "Aplicaciones de negocio y usuario final", "Negocio", [
        "amazon-connect", "amazon-ses", "amazon-workspaces", "amazon-appstream",
        "amazon-workspaces-secure-browser",
        "aws-activate-iq-ams",
    ]),
]


def all_slugs():
    return [s for _, _, _, slugs in CATS for s in slugs]


def spec_path(slug):
    if slug != SPOT_SLUG:
        return ROOT / f"{slug}.json"
    # La copia local permite regenerar la documentación en equipos sin el skill.
    return SPOT_JSON if SPOT_JSON.exists() else ROOT / "sources" / f"{slug}.json"


def load_spec(slug):
    return json.loads(spec_path(slug).read_text(encoding="utf-8"))


def check_complete():
    """Devuelve la lista de archivos que faltan (vacía si la colección está completa)."""
    faltan = []
    for slug in all_slugs():
        for ext in (".html", ".png"):
            if not (ROOT / f"{slug}{ext}").exists():
                faltan.append(f"{slug}{ext}")
        if not spec_path(slug).exists():
            faltan.append(f"{slug}.json")
    return faltan
