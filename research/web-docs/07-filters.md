# Source: https://www.mltframework.org/plugins/PluginsFilters/

# MLT Filter Plugins (categorized)

## Audio
| Filter | Description |
|---|---|
| audiochannels | Convert Audio Channel Count |
| audioconvert | Audio Sample Format Converter |
| audiolevel | Audio Levels |
| audiolevelgraph | Audio Level Visualization |
| audiomap | Remap Channels |
| audioseam | Audio Seam |
| audiospectrum | Audio Spectrum |
| audiowaveform | Audio Waveform |
| ambisonic-decoder | Ambisonic Decoder |
| ambisonic-encoder | Ambisonic Encoder |
| panner | Audio Pan |
| swresample | FFmpeg Audio Resampler |
| volume | Volume |
| mono | Mixdown |
| resample | Resample |
| loudness | Loudness |
| loudness_meter | Loudness Meter |
| dynamic_loudness | Dynamic Loudness |
| sox | SoX |
| ladspa | LADSPA |

## Color / Video
| Filter | Description |
|---|---|
| affine | Transform |
| avcolor_space / avcolour_space | FFmpeg Image Converter |
| brightness | Brightness |
| chroma | Chroma Key |
| chroma_hold | Chroma Hold |
| color_transform | Colorspace & Transfer Characteristics |
| gamma | Gamma |
| greyscale / grayscale | Convert to greyscale |
| hslprimaries | HSL Primaries |
| hslrange | HSL Range |
| imageconvert | Basic Image Converter |
| invert | Invert |
| lift_gamma_gain | Lift, Gamma, Gain |
| lumakey | Lumakey |
| lumaliftgaingamma | LumaLiftGainGamma |
| sepia | Sepia |
| sws_colortransform | libswscale Color Transform |
| swscale | FFmpeg Image Scaler |
| tcolor | Technicolor |
| rgblut | RGBLUT |
| gradientmap | Gradient Map |

## Blur / Denoise
| Filter | Description |
|---|---|
| box_blur | Box Blur |

## Geometry
| Filter | Description |
|---|---|
| crop | Crop |
| rescale | Rescale |
| resize | Pad |
| rotate | Rotate |

## Text / Graphics
| Filter | Description |
|---|---|
| dynamictext | Dynamic text |
| qtext | QText |
| text | Text |
| timer | Timer |
| typewriter | TypeWriter |

## Effects
| Filter | Description |
|---|---|
| autofade | Auto Fade |
| BurningTV / burningtv | BurningTV |
| charcoal | Charcoal |
| choppy | Choppy |
| dance | Dance |
| dropshadow | Drop Shadow |
| dust | Dust |
| freeze | Freeze frame |
| grain | Grain |
| lightshow | Light Show |
| lines | Scratchlines |
| mirror | Mirror |
| oldfilm | Oldfilm |
| outline | Outline |
| shape | Shape Alpha |
| spot_remover | Spot Remover |
| strobe | Alpha strobing |
| vignette | Vignette Effect |
| wave | Wave |

## Specialized
| Filter | Description |
|---|---|
| deinterlace | Xine deinterlacer |
| deshake | Vid.Stab Deshake |
| fft | FFT |
| fieldorder | Field order |
| jack | JACK |
| luma | Wipe |
| mask_apply | Apply a filter mask |
| mask_start | Setup a filter mask |
| rotoscoping | Rotoscoping |
| subtitle | Subtitle |
| subtitle_feed | Subtitle |
| watermark | Overlay (deprecated; use composite/qtblend) |

## AVFilter (FFmpeg-bridged, 400+)
Audio: acompressor, aecho, agate, aphaser, etc.
Video: chromakey, colorbalance, curves, delogo, etc.
Detection: blackdetect, blurdetect, cropdetect, etc.

## Frei0r (200+)
Color: balanc0r, colgate, contrast0r, etc.
Distortion: distort0r, glitch0r, kaleid0sc0pe, etc.
Analysis: heatmap0r, measure_pr0be, etc.
