// Bildschirmfoto von GPUfanBox ohne Zugriff auf den Treiber: echtes MainForm, aber ein FanController mit festen
// Beispielwerten (dieselben Messwerte wie im README-Bild). Ersetzt beim Übersetzen src\FanController.cs.
using System;
using System.Collections.Generic;
using System.Drawing;
using System.Linq;
using System.Windows.Forms;

namespace GPUfanBox
{
    internal enum FanMode { Auto, Manual, Curve }

    internal sealed class FanController
    {
        public const int EmergencyTemp = 85;
        public string[] GpuNames => new[] { "NVIDIA GeForce RTX 3060" };
        public int GpuIndex => 0;
        public int? Temperature => 32;
        public CoolerState[] Coolers => new[]
        {
            new CoolerState { Id = 1, Level = 40, Rpm = 471, MinLevel = 30, MaxLevel = 100 },
            new CoolerState { Id = 2, Level = 40, Rpm = 469, MinLevel = 30, MaxLevel = 100 }
        };
        public int? Target => 40;
        public bool Emergency => false;
        public string Error => null;
        public int MinLevel => 30;
        public int MaxLevel => 100;
        public void ForceReapply() { }
        public void Tick(Settings s) { }
        public void RestoreAuto() { }
        public static int Interpolate(IList<Point> pts, double temp) => 40;
    }

    internal static class Shot
    {
        [STAThread]
        private static void Main(string[] args)   // <de|en> <Ziel.png>
        {
            Application.EnableVisualStyles();
            Application.SetCompatibleTextRenderingDefault(false);
            var s = new Settings
            {
                Mode = FanMode.Curve, ManualPercent = 50, Theme = ThemeMode.Dark, TrayHintShown = true,
                Language = args[0] == "en" ? AppLanguage.English : AppLanguage.German,
                Curve = new List<Point> { new Point(20, 40), new Point(60, 40), new Point(74, 58), new Point(80, 80), new Point(85, 100) }
            };
            L.Current = s.Language;
            Theme.Current = Theme.Resolve(s.Theme);
            var f = new MainForm(s, false) { StartPosition = FormStartPosition.Manual, Location = new Point(60, 60), ShowInTaskbar = false };
            var t = new Timer { Interval = 1500 };
            t.Tick += (o, e) =>
            {
                t.Stop();
                using (var bmp = new Bitmap(f.Width, f.Height))
                {
                    f.DrawToBitmap(bmp, new Rectangle(0, 0, f.Width, f.Height));
                    var c = f.PointToScreen(Point.Empty);
                    var r = new Rectangle(c.X - f.Left, c.Y - f.Top, f.ClientSize.Width, f.ClientSize.Height);
                    using (var cut = bmp.Clone(r, bmp.PixelFormat)) cut.Save(args[1], System.Drawing.Imaging.ImageFormat.Png);
                }
                Environment.Exit(0);   // ohne Speichern: die Einstellungen des Nutzers bleiben unberührt
            };
            t.Start();
            Application.Run(f);
        }
    }
}
