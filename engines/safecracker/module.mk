MODULE := engines/safecracker

MODULE_OBJS := cdarchive.o metaengine.o

ifneq ($(ENABLE_SAFECRACKER),)
ifneq ($(ENABLE_SAFECRACKER):$(ENABLE_DIRECTOR),STATIC_PLUGIN:STATIC_PLUGIN)
$(error Safecracker requires both Safecracker and Director to be enabled as static engines)
endif
endif

include $(srcdir)/rules.mk

DETECT_OBJS += $(MODULE)/detection.o
