@echo off 

set toPublicize=Assembly-CSharp.dll Assembly-CSharp-firstpass.dll Zeepkist.dll ZeepkistNetworking.dll UnityEngine.dll UnityEngine.IMGUIModule.dll UnityEngine.UI.dll UnityEngine.UIElementsModule.dll UnityEngine.UIElementsNativeModule.dll UnityEngine.UIModule.dll Imui.dll

set exePath=%1
echo exePath: %exePath% 

@REM Remove quotes
set exePath=%exePath:"=%

set managedPath=%exePath:.exe=_Data\Managed%
echo managedPath: %managedPath%

set outPath=%~dp0\package\lib

@REM Strip all assembiles, but keep them private.
%~dp0\tools\NStrip.exe "%managedPath%" -o %outPath%

@REM Strip and publicize assemblies from toPublicize.
(for %%a in (%toPublicize%) do (
  echo a: %%a

  %~dp0\tools\NStrip.exe "%managedPath%\%%a" -o "%outPath%\%%a" -cg -p --cg-exclude-events
))

if not defined CI pause
