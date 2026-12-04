#pragma once
namespace boost { struct progress_display {
    explicit progress_display(unsigned long) {}
    progress_display &operator++() { return *this; }
}; }
