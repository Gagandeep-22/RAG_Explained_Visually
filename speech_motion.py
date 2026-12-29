import numpy as np

def openings(audio,n):
    """Four degrees of opening relative to this take's loud syllables."""
    rms=np.sqrt(np.mean(np.pad(audio,(0,(-len(audio))%n)).reshape(-1,n)**2,axis=1))
    # Smooth single-frame spikes while preserving short consonant closures.
    rms=np.convolve(np.pad(rms,(1,1)),[.18,.66,.16],mode='valid')
    loud=max(.025,np.percentile(rms,90))
    return np.searchsorted([.10,.33,.62,.90],rms/loud).tolist()

