.. SPDX-FileCopyrightText: 2021 Intel Corporation
..
.. SPDX-License-Identifier: CC-BY-4.0

=================================
|vpl_short_name| Experimental API
=================================

All API entries defined under the ONEVPL_EXPERIMENTAL macro are considered as
experimental. Backward compatibility is not guaranteed for these features.
Future presence is not guaranteed as well.

By default, experimental API is turned off in the header files. To enable
it, need to define ONEVPL_EXPERIMENTAL macro during the application
compilation stage.

The following is a list of experimental interfaces, starting from API version
2.6.

.. _experimental-api-table:

.. list-table:: Experimental API
   :header-rows: 1
   :widths: auto

   * - **Experimental API**
     - **Added in API Version**
     - **Removed in API Version**
     - **Removal Reason**
   * - :cpp:struct:`mfxExtendedDeviceId`
     - 2.6
     - 2.10 
     - Moved to production
   * - ``mfxExtCodingOption3::CPUEncToolsProcessing``
     - 2.6
     - 2.10
     - Redundant parameter
   * - :cpp:type:`mfxExtRefListCtrl`
     - 2.6
     - 2.8
     - Moved to production
   * - :cpp:enumerator:`MFX_EXTBUFF_UNIVERSAL_REFLIST_CTRL`
     - 2.6
     - 2.8
     - Moved to production
   * - Extended enum for :cpp:member:`mfxExtDecodeErrorReport::ErrorTypes`
     - 2.6
     - 2.7
     - Moved to production
   * - :cpp:enumerator:`mfxHandleType::MFX_HANDLE_PXP_CONTEXT`
     - 2.6
     - 2.7
     - Moved to production
   * - :cpp:struct:`mfxRefInterface`
     - 2.7
     - 2.10 
     - Moved to production
   * - All definitions in mfxencodestats.h
     - 2.7
     -
     -
   * - :cpp:enumerator:`MFX_FOURCC_ABGR16F` FourCC definition
     - 2.8
     - 2.10
     - Moved to production
   * - :cpp:enumerator:`MFX_CONTENT_NOISY_VIDEO` ContentInfo definition
     - 2.8
     - 2.10 
     - Moved to production
   * - Camera Processing API for RAW acceleration
     - 2.8
     - 2.10
     - Moved to production
   * - Hint to disable external video frames caching for GPU copy
     - 2.8
     - 2.10 
     - Moved to production
   * - :cpp:member:`mfxExtMBQP::Pitch`
     - 2.8
     - 2.10
     - Moved to production
   * - ``mfxExtSyncSubmission``
     - 2.9
     - 2.11
     - Removed from API
   * - :cpp:struct:`mfxExtVPPPercEncPrefilter`
     - 2.9
     -
     -
   * - :cpp:member:`mfxExtendedDeviceId::RevisionID`
     - 2.9
     - 2.10 
     - Moved to production
   * - :cpp:struct:`extDeviceUUID`
     - 2.9
     - 2.10 
     - Moved to production
   * - :cpp:struct:`mfxExtTuneEncodeQuality`
     - 2.9
     -
     -
   * - ``MFX_ENCODE_TUNE_DEFAULT``
     - 2.9
     - 2.10
     - Changed to :cpp:enumerator:`MFX_ENCODE_TUNE_OFF`
   * - :cpp:enumerator:`MFX_ENCODE_TUNE_PSNR`
     - 2.9
     -
     -
   * - :cpp:enumerator:`MFX_ENCODE_TUNE_SSIM`
     - 2.9
     -
     -
   * - :cpp:enumerator:`MFX_ENCODE_TUNE_MS_SSIM`
     - 2.9
     -
     -
   * - :cpp:enumerator:`MFX_ENCODE_TUNE_VMAF`
     - 2.9
     -
     -
   * - :cpp:enumerator:`MFX_ENCODE_TUNE_PERCEPTUAL`
     - 2.9
     -
     -
   * - :cpp:enumerator:`MFX_EXTBUFF_TUNE_ENCODE_QUALITY`
     - 2.9
     -
     -
   * - ``mfxAutoSelectImplDeviceHandle``
     - 2.9
     - 2.11
     - Removed from API
   * - ``mfxAutoSelectImplType``
     - 2.9
     - 2.11
     - Removed from API
   * - ``mfxAutoSelectImplType::MFX_AUTO_SELECT_IMPL_TYPE_UNKNOWN``
     - 2.9
     - 2.11
     - Removed from API
   * - ``mfxAutoSelectImplType::MFX_AUTO_SELECT_IMPL_TYPE_DEVICE_HANDLE``
     - 2.9
     - 2.11
     - Removed from API
   * - :cpp:enumerator:`MFX_CORRUPTION_HW_RESET`
     - 2.10
     -
     -
   * - :cpp:enumerator:`MFX_ENCODE_TUNE_OFF`
     - 2.10
     -
     -
   * - :cpp:struct:`mfxMemoryInterface`
     - 2.10
     -
     -
   * - :cpp:enumerator:`mfxHandleType::MFX_HANDLE_MEMORY_INTERFACE`
     - 2.10
     -
     -
   * - :cpp:enum:`mfxSurfaceComponent`
     - 2.10
     -
     -
   * - :cpp:enum:`mfxSurfaceType`
     - 2.10
     -
     -
   * - :cpp:struct:`mfxSurfaceHeader`
     - 2.10
     -
     -
   * - :cpp:struct:`mfxSurfaceInterface`
     - 2.10
     -
     -
   * - :cpp:struct:`mfxSurfaceD3D11Tex2D`
     - 2.10
     -
     -
   * - :cpp:struct:`mfxSurfaceVAAPI`
     - 2.10
     -
     -
   * - :cpp:struct:`mfxSurfaceOpenCLImg2D`
     - 2.10
     -
     -
   * - :cpp:struct:`mfxExtSurfaceOpenCLImg2DExportDescription`
     - 2.10
     -
     -
   * - :cpp:enumerator:`mfxImplCapsDeliveryFormat::MFX_IMPLCAPS_SURFACE_TYPES`
     - 2.10
     -
     -
   * - :cpp:struct:`mfxSurfaceTypesSupported`
     - 2.10
     -
     -
   * - :cpp:struct:`mfxConfigInterface`
     - 2.10
     - 2.11
     - Moved to production
   * - :cpp:enumerator:`mfxHandleType::MFX_HANDLE_CONFIG_INTERFACE`
     - 2.10
     - 2.11
     - Moved to production
   * - :cpp:enum:`mfxStructureType`
     - 2.10
     - 2.11
     - Moved to production
   * - :cpp:enumerator:`mfxStatus::MFX_ERR_MORE_EXTBUFFER`
     - 2.10
     - 2.11
     - Moved to production
   * - :cpp:enum:`mfx3DLutInterpolationMethod`
     - 2.11
     - 2.17
     - Moved to production
   * - :cpp:struct:`mfxSurfaceD3D12Tex2D`
     - 2.11
     -
     -
   * - :cpp:struct:`mfxExtSurfaceD3D12Tex2DExportDescription`
     - 2.11
     -
     -
   * - :cpp:struct:`mfxExtVPPAISuperResolution`
     - 2.11
     - 2.13
     - Moved to production
   * - :cpp:enum:`mfxAISuperResolutionMode`
     - 2.11
     - 2.13
     - Moved to production
   * - :cpp:struct:`mfxExtQualityInfoMode`
     - 2.11
     - 2.13
     - Moved to production
   * - :cpp:struct:`mfxExtQualityInfoOutput`
     - 2.11
     - 2.13
     - Moved to production
   * - :cpp:enum:`mfxQualityInfoMode`
     - 2.11
     - 2.13
     - Moved to production
   * - :cpp:enumerator:`MFX_GPUCOPY_FAST`
     - 2.11
     -
     -
   * - :cpp:struct:`mfxExtAV1ScreenContentTools`
     - 2.11
     - 2.13
     - Moved to production
   * - :cpp:struct:`mfxExtAlphaChannelEncCtrl`
     - 2.11
     - 2.13
     - Moved to production
   * - :cpp:struct:`mfxExtAlphaChannelSurface`
     - 2.11
     - 2.13
     - Moved to production
   * - :cpp:struct:`mfxSurfaceVulkanImg2D`
     - 2.12
     -
     -
   * - :cpp:struct:`mfxExtSurfaceVulkanImg2DExportDescription`
     - 2.12
     -
     -
   * - :cpp:struct:`mfxExtVPPAIFrameInterpolation`
     - 2.12
     - 2.13
     - Moved to production
   * - :cpp:enum:`mfxAIFrameInterpolationMode`
     - 2.12
     - 2.13
     - Moved to production
   * - :cpp:enumerator:`MFX_AI_FRAME_INTERPOLATION_MODE_BEST_SPEED`
     - 2.14
     -
     -
   * - :cpp:enumerator:`MFX_AI_FRAME_INTERPOLATION_MODE_BEST_QUALITY`
     - 2.14
     -
     -
   * - :cpp:enumerator:`MFX_AI_SUPER_RESOLUTION_MODE_SHARPEN`
     - 2.14
     -
     -
   * - :cpp:enumerator:`MFX_AI_SUPER_RESOLUTION_MODE_ARTIFACTREMOVAL`
     - 2.14
     -
     -
   * - :cpp:enum:`mfxAISuperResolutionAlgorithm`
     - 2.14
     -
     -
   * - :cpp:func:`MFXQueryImplsProperties`
     - 2.15
     -
     -
   * - :cpp:struct:`mfxQueryProperty`
     - 2.15
     -
     -
   * - :cpp:enumerator:`mfxVariantType::MFX_VARIANT_TYPE_QUERY`
     - 2.15
     -
     -
   * - ``mfxEncoderDescription::encoder::ReportedStats``
     - 2.7
     - 2.15
     - Removed from API
   * - :cpp:struct:`mfxDecExtDescription`
     - 2.15
     -
     -
   * - :cpp:struct:`mfxDecMemExtDescription`
     - 2.15
     -
     -
   * - :cpp:struct:`mfxEncExtDescription`
     - 2.15
     -
     -
   * - :cpp:struct:`mfxEncMemExtDescription`
     - 2.15
     -
     -
   * - :cpp:struct:`mfxExtAIEncCtrl`
     - 2.16
     -
     -
   * - :cpp:struct:`mfxExtEncPreProcessing`
     - 2.17
     -
     -
   * - :cpp:member:`mfxMemoryInterface::GetBitstreamBuffer`
     - 2.17
     -
     -
   * - :cpp:enumerator:`MFX_BITSTREAM_IN_VIDEO_MEMORY`
     - 2.17
     -
     -
	 
   * - :cpp:member:`mfxInfoMFX::OutputCscCapsLow`
     - 2.17
     -
     -  
	 
   * - :cpp:member:`mfxInfoMFX::OutputCscCapsHigh`
     - 2.17
     -
     - 
	 
   * - :cpp:member:`mfxInfoMFX::OutputScalingRatioCaps`
     - 2.17
     -
     - 
	 
   * - :cpp:enumerator:`DEC_CSC_NOT_SUPPORTED`
     - 2.17
     -
     - 
	 
   * - :cpp:enumerator:`DEC_CSC_NV12_SUPPORTED_BIT`
     - 2.17
     -
     - 
	 
   * - :cpp:enumerator:`DEC_CSC_P016_SUPPORTED_BIT`
     - 2.17
     -
     - 
	 
   * - :cpp:enumerator:`DEC_CSC_YUY2_SUPPORTED_BIT`
     - 2.17
     -
     - 
	 
   * - :cpp:enumerator:`DEC_CSC_Y216_SUPPORTED_BIT`
     - 2.17
     -
     - 
	 
   * - :cpp:enumerator:`DEC_CSC_AYUV_SUPPORTED_BIT`
     - 2.17
     -
     - 
	 
   * - :cpp:enumerator:`DEC_CSC_Y416_SUPPORTED_BIT`
     - 2.17
     -
     - 
	 
   * - :cpp:enumerator:`DEC_CSC_AYUV_RGBA8_SUPPORTED_BIT`
     - 2.17
     -
     - 
	 
   * - :cpp:enumerator:`DEC_CSC_Y416_RGBA16_SUPPORTED_BIT`
     - 2.17
     -
     - 
	 
   * - :cpp:enumerator:`DEC_CSC_RGBA8_SUPPORTED_BIT`
     - 2.17
     -
     - 
	 
   * - :cpp:enumerator:`DEC_CSC_RGBA16_SUPPORTED_BIT`
     - 2.17
     -
     - 
	 
   * - :cpp:enumerator:`DEC_CSC_RGBA16F_SUPPORTED_BIT`
     - 2.17
     -
     - 
	 
   * - :cpp:enumerator:`DEC_SCALING_NOT_SUPPORTED`
     - 2.17
     -
     - 
	 
   * - :cpp:enumerator:`DEC_DOWNSCALING_RATIO_W2_H2_SUPPORTED_BIT`
     - 2.17
     -
     - 
	 
   * - :cpp:enumerator:`DEC_DOWNSCALING_RATIO_W4_H4_SUPPORTED_BIT`
     - 2.17
     -
     -

   * - :cpp:member:`mfxInfoMFX::AlphaChannelExist`
     - 2.17
     -
     -

   * - :cpp:member:`mfxInfoMFX::LosslessAlpha`
     - 2.17
     -
     -

   * - :cpp:member:`mfxInfoMFX::PreMultipliedAlpha`
     - 2.17
     -
     -

   * - :cpp:member:`mfxExtVPP3DLut::LutUpdated`
     - 2.18
     -
     -

   * - :cpp:member:`mfxExtVPPAIFrameInterpolation::TimestepCount`
     - 2.18
     -
     -

   * - :cpp:member:`mfxExtVPPAIFrameInterpolation::pTimesteps`
     - 2.18
     -
     -
   * - :cpp:enumerator:`MFX_AI_SUPER_RESOLUTION_ALGORITHM_XPU_SPEED`
     - 2.18
     -
     -
   * - :cpp:enumerator:`MFX_AI_SUPER_RESOLUTION_ALGORITHM_XPU_QUALITY`
     - 2.18
     -
     -
   * - :cpp:member:`mfxExtEncPreProcessing::BQLevel`
     - 2.18
     -
     -
