# openvps-cli

سطر أوامر رسمي مفتوح المصدر لإدارة حسابك على [OpenVPS](https://openvps.dev) عبر [واجهة الـ API الموثّقة](https://docs.openvps.dev).

A command-line client for the documented [OpenVPS API](https://docs.openvps.dev). Pure Python 3, no dependencies.

## التثبيت / Install

```bash
git clone https://github.com/OpenVPS/openvps-cli.git
cd openvps-cli
chmod +x openvps.py
# اختياريًا: أضفه إلى PATH / optionally put it on your PATH
sudo ln -s "$PWD/openvps.py" /usr/local/bin/openvps
```

## الإعداد / Setup

أنشئ مفتاح API من صفحة الملف الشخصي في حسابك على OpenVPS، ثم:

Create an API key from your OpenVPS profile page, then:

```bash
export OPENVPS_API_KEY="مفتاحك هنا"
```

> لا تضع المفتاح في كود أو صفحة متاحة للزوار — الـ API لا يفعّل CORS افتراضيًا.
> Never expose the key in client-side code; the API does not enable CORS by default.

## الاستخدام / Usage

```bash
openvps me                          # بيانات حسابك / your account
openvps profile get                 # عرض الملف الشخصي / show profile
openvps profile update --name "اسم جديد" --country EG
openvps services --limit 20         # قائمة الخدمات / list services
openvps invoices --limit 20         # الفواتير / invoices
openvps domains                     # النطاقات / domains
```

كل الأوامر تطبع JSON مرتّب. مسارات القوائم تقبل `--limit` (الحد الأقصى 100، الافتراضي 50) و`--offset`.

All commands print pretty JSON. List endpoints accept `--limit` (max 100, default 50) and `--offset`.

## نطاق العمليات / Scope

الأداة تغطي المسارات الموثّقة فقط في [docs.openvps.dev](https://docs.openvps.dev):

| الأمر | المسار | الصلاحية المطلوبة |
|---|---|---|
| `me` | `GET /v1/me` | `profile:read` |
| `profile get` | `GET /v1/profile` | `profile:read` |
| `profile update` | `PATCH /v1/profile` | `profile:write` |
| `services` | `GET /v1/services` | `services:read` |
| `invoices` | `GET /v1/invoices` | `invoices:read` |
| `domains` | `GET /v1/domains` | `domains:read` |

**TODO:** عمليات الإنشاء وإعادة التشغيل والسناب شوت غير موثّقة في الـ API العام حتى الآن — ستُضاف فور توثيقها.
Server create / reboot / snapshot operations are not part of the documented public API yet; they will be added once documented.

## المساهمة / Contributing

البلاغات والـ pull requests مرحّب بها. Issues and pull requests are welcome.

## الرخصة / License

[MIT](LICENSE)
