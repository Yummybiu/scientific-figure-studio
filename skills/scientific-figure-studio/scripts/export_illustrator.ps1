param(
  [Parameter(Mandatory=$true)][string]$InputSvg,
  [Parameter(Mandatory=$true)][string]$OutputDir,
  [switch]$Force
)
$ErrorActionPreference = 'Stop'
$taskInput = $ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($InputSvg)
if ([IO.Path]::GetExtension($taskInput) -ne ".svg" -or -not (Test-Path -LiteralPath $taskInput -PathType Leaf)) { throw "Missing candidate SVG: $taskInput" }
$Name = [IO.Path]::GetFileNameWithoutExtension($taskInput)
$taskMasterDir = $ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($OutputDir)
foreach ($taskSuffix in @('.ai','_native.pdf','_native.jsx','_native_receipt.json')) {
  if ((Test-Path -LiteralPath (Join-Path $taskMasterDir ($Name + $taskSuffix))) -and -not $Force) {
    throw 'Output already exists. Choose another output directory or explicitly pass -Force.'
  }
}
New-Item -ItemType Directory -Path $taskMasterDir -Force | Out-Null
$taskJobs = @(@{
  source = $taskInput.Replace('\','/')
  ai = (Join-Path $taskMasterDir ($Name + '.ai')).Replace('\','/')
  pdf = (Join-Path $taskMasterDir ($Name + '_native.pdf')).Replace('\','/')
})
$taskJson = ConvertTo-Json -InputObject $taskJobs -Depth 4 -Compress
$taskScript = @'
(function () {
  var jobs = JOBS, appLevel = app.userInteractionLevel, document = null, records = [];
  function quoted(s) { return '"' + String(s).replace(/\\/g,'\\\\').replace(/"/g,'\\"') + '"'; }
  function inventory(d) {
    var r=d.artboards[0].artboardRect, names={}, fs=[], t;
    for(t=0;t<d.textFrames.length;t++)names[d.textFrames[t].textRange.characterAttributes.textFont.name]=true;
    for(t in names)if(names.hasOwnProperty(t))fs.push(quoted(t));
    return {text:d.textFrames.length,paths:d.pathItems.length,images:d.rasterItems.length,linked:d.placedItems.length,width:r[2]-r[0],height:r[1]-r[3],fonts:fs};
  }
  try {
    app.userInteractionLevel=UserInteractionLevel.DONTDISPLAYALERTS;
    for(var i=0;i<jobs.length;i++) {
      var sourceFile=new File(jobs[i].source);
      var targets=[sourceFile.fsName.toLowerCase(),new File(jobs[i].ai).fsName.toLowerCase(),new File(jobs[i].pdf).fsName.toLowerCase()];
      for (var k=0;k<app.documents.length;k++) {
        var openName="";
        try { openName=app.documents[k].fullName.fsName.toLowerCase(); } catch (unsaved) { continue; }
        for (var u=0;u<targets.length;u++) if(openName===targets[u]) throw Error("Close the open source or destination before conversion.");
      }
      document=app.open(sourceFile);
      while(document.placedItems.length)document.placedItems[0].embed();
      var before=inventory(document), options=new IllustratorSaveOptions();
      options.pdfCompatible=true;options.compressed=true;
      document.saveAs(new File(jobs[i].ai),options);
      var pdf=new PDFSaveOptions();pdf.preserveEditability=false;pdf.viewAfterSaving=false;
      pdf.colorCompression=CompressionQuality.ZIP8BIT;pdf.colorDownsampling=0;pdf.colorDownsamplingMethod=DownsampleMethod.NODOWNSAMPLE;
      pdf.grayscaleCompression=CompressionQuality.ZIP8BIT;pdf.grayscaleDownsampling=0;pdf.grayscaleDownsamplingMethod=DownsampleMethod.NODOWNSAMPLE;
      document.saveAs(new File(jobs[i].pdf),pdf);
      document.close(SaveOptions.DONOTSAVECHANGES);document=null;
      document=app.open(new File(jobs[i].ai));var after=inventory(document);
      if(before.text!==after.text||before.paths!==after.paths||before.images!==after.images||after.linked!==0)throw Error('Native reopen integrity mismatch');
      records.push('{"ai":'+quoted(jobs[i].ai)+',"pdf":'+quoted(jobs[i].pdf)+',"live_text_objects":'+after.text+',"path_objects":'+after.paths+',"embedded_images":'+after.images+',"linked_images":'+after.linked+',"width_pt":'+after.width+',"height_pt":'+after.height+',"fonts":['+after.fonts.join(',')+']}');
      document.close(SaveOptions.DONOTSAVECHANGES);document=null;
    }
    return '{"application_version":'+quoted(app.version)+',"purpose":"native conversion and reopen integrity; not an aesthetic review","figures":['+records.join(',')+']}';
  } finally {
    try { if(document)document.close(SaveOptions.DONOTSAVECHANGES); }
    finally { app.userInteractionLevel=appLevel; }
  }
})();
'@
$taskScript = $taskScript.Replace('JOBS',$taskJson)
$taskScriptPath = Join-Path $taskMasterDir ($Name + '_native.jsx')
[IO.File]::WriteAllText($taskScriptPath,$taskScript,[Text.UTF8Encoding]::new($false))
$taskIllustrator = New-Object -ComObject Illustrator.Application
$taskResult = $taskIllustrator.DoJavaScript($taskScript)
$taskReceipt = Join-Path $taskMasterDir ($Name + '_native_receipt.json')
[IO.File]::WriteAllText($taskReceipt,$taskResult,[Text.UTF8Encoding]::new($false))
Write-Output $taskResult
