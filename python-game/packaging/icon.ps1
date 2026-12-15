# Draw the launcher's lantern motif without reading any game artwork.
param([Parameter(Mandatory)][string]$Destination)
Add-Type -AssemblyName System.Drawing
$image = [System.Drawing.Bitmap]::new(256, 256)
$canvas = [System.Drawing.Graphics]::FromImage($image)
$canvas.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::AntiAlias
$ink = [System.Drawing.SolidBrush]::new([System.Drawing.ColorTranslator]::FromHtml('#13443E'))
$red = [System.Drawing.SolidBrush]::new([System.Drawing.ColorTranslator]::FromHtml('#D64329'))
$gold = [System.Drawing.SolidBrush]::new([System.Drawing.ColorTranslator]::FromHtml('#FFCE78'))
$stroke = [System.Drawing.Pen]::new($gold, 7)
$png = [System.IO.MemoryStream]::new()
try {
    $canvas.FillEllipse($ink, 3, 3, 250, 250)
    $canvas.FillRectangle($gold, 122, 30, 12, 196)
    $canvas.FillRectangle($gold, 92, 50, 72, 144)
    $canvas.FillEllipse($red, 42, 62, 172, 120)
    $canvas.DrawEllipse($stroke, 42, 62, 172, 120)
    $canvas.DrawEllipse($stroke, 87, 62, 82, 120)
    $canvas.DrawLine($stroke, 42, 122, 214, 122)
    $image.Save($png, [System.Drawing.Imaging.ImageFormat]::Png)
    $writer = [System.IO.BinaryWriter]::new([System.IO.File]::Create($Destination))
    try {
        # One PNG-backed 256px icon. The directory occupies 22 bytes.
        $writer.Write([byte[]](0,0, 1,0, 1,0))
        $writer.Write([byte[]](0,0,0,0, 1,0, 32,0))
        $writer.Write([int]$png.Length)
        $writer.Write([int]22)
        $writer.Write($png.ToArray())
    } finally { $writer.Dispose() }
} finally {
    foreach ($object in @($png, $stroke, $gold, $red, $ink, $canvas, $image)) { $object.Dispose() }
}
