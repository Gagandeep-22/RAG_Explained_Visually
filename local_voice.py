"""Offline preview speech for the RAG episode."""
import os
import subprocess as sp

flite=' flite ' in sp.check_output(['ffmpeg','-hide_banner','-filters'],text=True)
if not flite and os.name!='nt':
    raise RuntimeError('Use an FFmpeg build with the flite filter for offline speech.')

def windows_voice(who,src,temp):
    # Pass only a fixed script to PowerShell. User dialogue stays in a text file.
    script="""
    $ErrorActionPreference = 'Stop'
    Add-Type -AssemblyName System.Speech
    $s = New-Object System.Speech.Synthesis.SpeechSynthesizer
    try {
        $s.SelectVoiceByHints([System.Speech.Synthesis.VoiceGender]$env:RAG_GENDER)
        $s.SetOutputToWaveFile($env:RAG_WAVE)
        $s.Speak([System.IO.File]::ReadAllText($env:RAG_TEXT))
    } finally { $s.Dispose() }
    """
    env=dict(os.environ,RAG_GENDER='Male' if who=='O' else 'Female',
             RAG_WAVE=str(temp.resolve()),RAG_TEXT=str(src.resolve()))
    sp.run(['powershell.exe','-NoProfile','-NonInteractive','-Command',script],env=env,check=True)

