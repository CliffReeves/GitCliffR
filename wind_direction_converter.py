def degrees_to_compass(degrees):
    """
    Convert wind direction in degrees to the nearest 16-point compass direction.
    
    Parameters:
    -----------
    degrees : float or int
        Wind direction in degrees (0-360), where 0° is North and degrees increase clockwise
        (90° = East, 180° = South, 270° = West)
    
    Returns:
    --------
    str
        The nearest compass direction from the 16-point compass rose:
        N, NNE, NE, ENE, E, ESE, SE, SSE, S, SSW, SW, WSW, W, WNW, NW, NNW
    
    Examples:
    ---------
    >>> degrees_to_compass(0)
    'N'
    >>> degrees_to_compass(45)
    'NE'
    >>> degrees_to_compass(123)
    'ESE'
    >>> degrees_to_compass(360)
    'N'
    """
    
    # Define the 16 compass directions in clockwise order starting from North
    compass_directions = [
        'N', 'NNE', 'NE', 'ENE',
        'E', 'ESE', 'SE', 'SSE',
        'S', 'SSW', 'SW', 'WSW',
        'W', 'WNW', 'NW', 'NNW'
    ]
    
    # Normalize the degrees to be within 0-360 range
    # This handles negative values and values greater than 360
    degrees = degrees % 360
    
    # Calculate the angle between each compass point
    # 360 degrees / 16 directions = 22.5 degrees per direction
    degrees_per_direction = 360 / len(compass_directions)
    
    # Add half of the angle range to shift the boundaries
    # This ensures that each direction covers an equal range centered on its true bearing
    # For example, N covers 348.75° to 11.25°, NNE covers 11.25° to 33.75°, etc.
    adjusted_degrees = degrees + (degrees_per_direction / 2)
    
    # Calculate the index of the nearest compass direction
    # Integer division gives us the index in the compass_directions list
    index = int(adjusted_degrees / degrees_per_direction) % len(compass_directions)
    
    # Return the corresponding compass direction
    return compass_directions[index]


# Example usage and testing
if __name__ == "__main__":
    # Test various wind directions
    test_directions = [0, 11, 22.5, 45, 67.5, 90, 135, 180, 225, 270, 315, 348.75, 360]
    
    print("Wind Direction Conversion Examples:")
    print("-" * 40)
    for direction in test_directions:
        compass = degrees_to_compass(direction)
        print(f"{direction:>6.2f}° → {compass}")